import unittest

import bundle_contract
from validate import widget_package


class LiveValidation(unittest.TestCase):
    def test_live_requires_supported_signed_bundle(self):
        node=dict(op='rect',box=[0,0,10,10])
        live=dict(api=1,interval=60,expandedSlots=5)
        panel=dict(api=2,layout=dict(small=[node],large=[node]),live=live)
        widget=dict(id='example',name='Example',kind='scene',studio=panel)
        package=dict(widgetApi=1,runtime='studio-native-v1',widgets=[widget])
        manifest=dict(type='corebar-app',bundledWidgets=package,compatibility=dict(minStudioVersion='0.52.91'))
        with self.assertRaisesRegex(ValueError,'0.52.92'):
            bundle_contract.validate(manifest,widget_package)
        manifest['compatibility']['minStudioVersion']='0.52.92'
        self.assertEqual(bundle_contract.validate(manifest,widget_package)[0]['id'],'example')
        for bad in [dict(interval=29),dict(api=True),dict(expandedSlots=6),dict(endpoint='forbidden')]:
            panel['live']={**live,**bad}
            with self.assertRaises(ValueError):
                bundle_contract.validate(manifest,widget_package)

        panel['live']=dict(live,secretLabel='Token',oauth=dict(provider='github-device',app='example'))
        with self.assertRaisesRegex(ValueError,'0.52.93'):
            bundle_contract.validate(manifest,widget_package)
        manifest['compatibility']['minStudioVersion']='0.52.93'
        bundle_contract.validate(manifest,widget_package)
        for option in [dict(provider='http'),dict(app='../invalid'),dict(endpoint='invalid'),dict(repositoryField='missing')]:
            panel['live']['oauth']={**dict(provider='github-device',app='example'),**option}
            with self.assertRaises(ValueError):
                bundle_contract.validate(manifest,widget_package)
