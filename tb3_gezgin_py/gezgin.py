import math

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def main():
    rclpy.init()
    navigator = BasicNavigator(node_name='gezgin')

    navigator.declare_parameter('baslangic', [0.0, 0.0, 0.0])
    bas_x, bas_y, bas_yon = navigator.get_parameter('baslangic').value
    baslangic = PoseStamped()
    baslangic.header.frame_id = 'map'
    baslangic.header.stamp = navigator.get_clock().now().to_msg()
    baslangic.pose.position.x = bas_x
    baslangic.pose.position.y = bas_y
    baslangic.pose.orientation.z = math.sin(bas_yon / 2.0)
    baslangic.pose.orientation.w = math.cos(bas_yon / 2.0)
    navigator.setInitialPose(baslangic)

    noktalar = []
    for i in range(1, 6):
        isim = 'nokta' + str(i)
        navigator.declare_parameter(isim, [0.0, 0.0, 0.0])
        noktalar.append(navigator.get_parameter(isim).value)

    navigator.get_logger().info('Nav2 ve başlangıç konumu bekleniyor...')
    navigator.waitUntilNav2Active()

    for i, (x, y, yon) in enumerate(noktalar, start=1):
        hedef = PoseStamped()
        hedef.header.frame_id = 'map'
        hedef.header.stamp = navigator.get_clock().now().to_msg()
        hedef.pose.position.x = x
        hedef.pose.position.y = y
        hedef.pose.orientation.z = math.sin(yon / 2.0)
        hedef.pose.orientation.w = math.cos(yon / 2.0)

        navigator.get_logger().info(f'{i}. noktaya gidiliyor: ({x}, {y})')
        if not navigator.goToPose(hedef):
            navigator.get_logger().error(f'{i}. nokta kabul edilmedi.')
            break
        while not navigator.isTaskComplete():
            pass

        sonuc = navigator.getResult()
        if sonuc == TaskResult.SUCCEEDED:
            navigator.get_logger().info(f'{i}. noktaya ulaşıldı.')
        elif sonuc == TaskResult.CANCELED:
            navigator.get_logger().info(f'{i}. nokta iptal edildi.')
            break
        else:
            navigator.get_logger().error(f'{i}. noktaya ulaşılamadı.')
            break

    navigator.destroy_node()
    rclpy.shutdown()
