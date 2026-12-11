import os

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    
    #Recupera il percorso del pacchetto installato
    package_dir = get_package_share_directory('proteo_description')
    
    #Carica il modello URDF
    urdf_file = os.path.join(
        package_dir,
        'urdf',
        'ReBot_Arm_DM.urdf')
    
    with open(urdf_file, 'r') as file:
        robot_description = file.read()
    
    rviz_config = os.path.join(
    package_dir,
    'rviz',
    'sleep_proteo.rviz'
    )
    
    #Nodo 1: pubblica la descrizione e le trasformazioni del robot
    robot_state_publisher_node = Node(
        package = 'robot_state_publisher',
        executable = 'robot_state_publisher',
        name = 'robot_state_publisher',
        parameters = [{
            'robot_description' : robot_description
        }]
    )
    
    # Nodo 2: interfaccia grafica per controllare i giunti
    joint_state_publisher_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui'
    )
    
    # Nodo 3: visualizzazione in RViz
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments = ['-d', rviz_config],
        output='screen'
    )
    
    return LaunchDescription([
        robot_state_publisher_node,
        joint_state_publisher_node,
        rviz_node
    ])