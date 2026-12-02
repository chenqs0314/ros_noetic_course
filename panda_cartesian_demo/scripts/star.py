#!/usr/bin/env python3
import rospy
import copy
import math
import sys
import moveit_commander
from geometry_msgs.msg import Pose
from visualization_msgs.msg import Marker

def main():
    moveit_commander.roscpp_initialize(sys.argv)
    rospy.init_node("star_marker_demo", anonymous=True)

    marker_pub = rospy.Publisher("/visualization_marker", Marker, queue_size=10)
    arm = moveit_commander.MoveGroupCommander("panda_arm")
    arm.set_max_velocity_scaling_factor(0.2)
    arm.set_max_acceleration_scaling_factor(0.2)

    start_pose = arm.get_current_pose().pose
    r = 0.08
    pts = []
    for i in range(5):
        ang = math.radians(90 + i * 72)
        pts.append([r * math.cos(ang), r * math.sin(ang)])
    seq = [0, 2, 4, 1, 3, 0]

    rospy.sleep(1.0)

    marker = Marker()
    marker.header.frame_id = "panda_link0"
    marker.header.stamp = rospy.Time.now()
    marker.ns = "star"
    marker.id = 0
    marker.type = Marker.LINE_STRIP
    marker.action = Marker.ADD
    marker.scale.x = 0.005
    marker.color.r = 0.0
    marker.color.g = 1.0
    marker.color.b = 0.0
    marker.color.a = 1.0

    # 固定五角星位置：在机械臂前方，z=0.3，不会被挡住
    base_x = 0.4
    base_y = 0.0
    base_z = 0.3

    for idx in seq:
        p = Pose().position
        p.x = base_x + pts[idx][0]
        p.y = base_y + pts[idx][1]
        p.z = base_z
        marker.points.append(p)

    for _ in range(15):
        marker_pub.publish(marker)
        rospy.sleep(0.15)

    rospy.loginfo("✅ 五角星marker已发送！位置在x=0.4,z=0.3")

    # 机械臂去跟着这个五角星点位走
    for idx in seq:
        target = Pose()
        target.orientation = start_pose.orientation
        target.position.x = base_x + pts[idx][0]
        target.position.y = base_y + pts[idx][1]
        target.position.z = base_z
        arm.set_pose_target(target)
        rospy.loginfo("回车走下一个顶点")
        input()
        arm.go(wait=True)
        arm.stop()
        arm.clear_pose_targets()

    moveit_commander.roscpp_shutdown()

if __name__ == "__main__":
    main()
