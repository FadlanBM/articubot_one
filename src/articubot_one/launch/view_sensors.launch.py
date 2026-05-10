import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node

def generate_launch_description():

    package_name='articubot_one'

    use_map = LaunchConfiguration('use_map')
    
    map_config_path = os.path.join(get_package_share_directory(package_name), 'config', 'map.rviz')
    sensors_config_path = os.path.join(get_package_share_directory(package_name), 'config', 'sensors.rviz')

    rviz_config_path = PythonExpression([
        "'", map_config_path, "' if '", use_map, "' == 'true' else '", sensors_config_path, "'"
    ])

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_path],
        output='screen'
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_map',
            default_value='false',
            description='Use map.rviz instead of sensors.rviz'),
        rviz_node
    ])
