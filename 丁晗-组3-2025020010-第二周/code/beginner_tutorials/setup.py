from setuptools import find_packages, setup

package_name = 'beginner_tutorials'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hedao',
    maintainer_email='moukexuedeheliludeng@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'hello_ros = beginner_tutorials.hello_ros:main',
        'talker = beginner_tutorials.talker:main',
        'listener = beginner_tutorials.listener:main',
        'draw_circle = beginner_tutorials.draw_circle:main',
    ],
  },

)
