name = 'zimg'

version = '3.1.0.hh.1.0.0'

authors = [
    'zimg',
]

description = '''image processing'''

with scope('config') as c:
    import os
    c.release_packages_path = os.environ['HH_REZ_REPO_RELEASE_EXT']
    c.plugins.release_hook.hh_emailer.recipients = []

requires = [
]

private_build_requires = [
]

variants = [
]

def commands():
    env.REZ_ZIMG_ROOT = '{root}'

uuid = 'repository.zimg'
