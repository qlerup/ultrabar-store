"""Keep package program validation on the trusted side of the Store boundary."""
import copy
import unittest
import json
from pathlib import Path
import tempfile
import zipfile

import program_contract
import studio_contract
import validate
import widget_studio_contract


class SubmissionProgramTests(unittest.TestCase):
    def setUp(self):
        self.panel = dict(api=2, settings=dict(api=1,fields=[
            dict(key='photos',type='string',label='Images',default='',maxLength=2048)]),
            sources=dict(photos='local.photos'),
            program=dict(api=1,pc=dict(album=dict(fit='cover',order='listed',removeLabel='Remove')),
                         core=dict(sequence=dict(intervalSeconds=5,effect='cut',effects=dict(cut=None)))))

    def test_audio_scope(self):
        audio = dict(slots=5, clips={'one':[0,0,500,1000]}, stop=[500,0,500,1000],
                     microphone='mic', monitor='listen', output='out', voiceGain='voice', clipGain='gain')
        fields = [dict(key=k,label=k,type='string',default='',maxLength=128)
                  for k in ('one','mic','listen','out')]
        fields += [dict(key=k,label=k,type='integer',default=50,min=0,max=100,step=1)
                   for k in ('voice','gain')]
        panel = dict(api=2,settings=dict(api=1,fields=fields),layout=dict(expanded=[]),
                     program=dict(api=1,pc=dict(audio=audio)))
        program_contract.validate(panel,'scene')
        with self.assertRaises(ValueError):
            program_contract.require_version([dict(studio=panel)],(0,52,96))
        for change in (dict(slots=6),dict(output='mic'),dict(command='bad'),dict(stop=[900,0,200,100])):
            with self.assertRaises(ValueError):
                bad = copy.deepcopy(panel)
                bad['program']['pc']['audio'].update(change)
                program_contract.validate(bad,'scene')
        nav = dict(previous=[0,0,100,100], next=[100,0,100,100], home=[200,0,100,100])
        audio['library'] = nav
        program_contract.require_version([dict(studio=panel)], (0,53,0))
        for value in (True, False):
            nav['swipe'] = value
            program_contract.validate(panel, 'scene')
            program_contract.require_version([dict(studio=panel)], (0,53,3))
            with self.assertRaises(ValueError):
                program_contract.require_version([dict(studio=panel)], (0,53,2))
        for value in (1, 0, 'true', None):
            nav['swipe'] = value
            with self.assertRaises(ValueError):
                program_contract.validate(panel, 'scene')
        del nav['swipe']
        style = dict(color='#58E6C6', opacity=35, radius=12)
        nav['progress'] = style
        program_contract.validate(panel, 'scene')
        with self.assertRaises(ValueError):
            program_contract.require_version([dict(studio=panel)], (0,53,2))
        for bad in (dict(color='red'), dict(radius=-1), dict(opacity=100), dict(opacity=True)):
            nav['progress'] = dict(style, **bad)
            with self.assertRaises(ValueError):
                program_contract.validate(panel, 'scene')
        del audio['library']
        audio['setup'] = dict(provider='vb-cable-46',trigger='firstOpen',
                              missing='Missing',retry='Open',starting='Checking',
                              opened='Setup opened',ready='Ready',linux='Sink')
        program_contract.validate(panel,'scene')
        with self.assertRaises(ValueError):
            program_contract.require_version([dict(studio=panel)],(0,52,98))
        for change in (dict(url='bad'),dict(trigger='always'),dict(provider='shell')):
            bad = copy.deepcopy(panel)
            bad['program']['pc']['audio']['setup'].update(change)
            with self.assertRaises(ValueError):
                program_contract.validate(bad,'scene')
        fields[1]['default']='preset'
        with self.assertRaises(ValueError):
            program_contract.validate(panel,'scene')

    def test_host_version_and_tracks(self):
        widget = dict(id='test',kind='slideshow',name='Album',studio=self.panel)
        data = dict(widgetApi=1,runtime='studio-native-v1',widgets=[widget])
        parsed = validate.widget_package(json.dumps(data).encode())
        program_contract.require_version(parsed,(0,52,95))
        with self.assertRaises(ValueError):
            program_contract.require_version(parsed,(0,52,94))
        seq = self.panel['program']['core']['sequence']
        seq['effects']['cut'] = dict(durationMs=400,easing='smooth',incoming=[[0,0,1,0,0],[1,1,1,0,0]])
        widget_studio_contract.validate(self.panel,'slideshow')
        for change in (dict(durationMs=True),dict(durationMs=10000),dict(easing='unknown'),
                       dict(incoming=[[0,0,1,0,0],[1,1,10,0,0]]),dict(script='invalid')):
            panel=copy.deepcopy(self.panel)
            panel['program']['core']['sequence']['effects']['cut'].update(change)
            with self.assertRaises(ValueError):
                widget_studio_contract.validate(panel,'slideshow')

    def test_disallow_unbound_source_and_excessive_nesting(self):
        nested = 'ok'
        for _ in range(13):
            nested = ['not',nested]
        for expr in (nested, ['eval','string'], '@entity.name', '@values.other', ['concat']+['x']*20):
            with self.assertRaises(ValueError):
                program_contract.mappings([['out',expr]],{'values','metrics'})

    def test_desktop_requires_matching_source_and_signed_data(self):
        entry = dict(type='corebar-app',desktop=dict(api=1,help='Test',activity=dict(
            intervalSeconds=5,bindings=dict(show='Example.exe'))),
            settings=dict(api=1,fields=[dict(key='show',label='Show',type='boolean',default=False)]),
            compatibility=dict(minStudioVersion='0.52.95'))
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'app.apk'
            with zipfile.ZipFile(path,'w') as archive:
                archive.writestr('assets/studio-desktop.json',json.dumps(entry['desktop']))
            self.assertTrue(any('studio-desktop' in issue for issue in studio_contract.required_files(path.parent,entry)))
            program_contract.inspect_desktop(path,entry)
            entry['desktop']['help']='Mismatch'
            with self.assertRaises(ValueError):
                program_contract.inspect_desktop(path,entry)
            entry['desktop']['activity']['bindings']['show']='../not-allowed'
            self.assertTrue(any(' / desktop:' in issue for issue in studio_contract.manifest_issues(entry)))
