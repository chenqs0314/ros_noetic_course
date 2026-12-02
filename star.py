# 粘贴代码，Ctrl+O 保存，Ctrl+X 退出
chmod +x star.py
cd ~/catkin_ws
catkin_make
source devel/setup.bash
#!/usr/bin/env python3
import rospy
import copy
import math
from moveit_commander import MoveGroupCommander, RobotCommander
from geometry_msgs.msg import Pose
from visualization_msgs.msg import Marker
from moveit_msgs.msg import DisplayTrajectory

def main():
    rospy.init_node("panda_star")
    robot = RobotCommander()
    arm = MoveGroupCommander("panda_arm")
    arm.set_max_velocity_scaling_factor(0.2)
    arm.set_max_acceleration_scaling_factor(0.2)

    marker_pub = rospy.Publisher("/trajectory_marker", Marker, queue_size=10)
    display_pub = rospy.Publisher("/move_group/display_planned_path", DisplayTrajectory, queue_size=10)

    rospy.sleep(0.5)
    start_pose = arm.get_current_pose().pose
    waypoints = []

    r = 0.1
    vertex = []
    for i in range(5):
        angle = math.radians(90 + i * 72)
        x = r * math.cos(angle)
        y = r * math.sin(angle)
        vertex.append([x, y])
    seq = [0, 2, 4, 1, 3, 0]
    for idx in seq:
        wpose = copy.deepcopy(start_pose)
        wpose.position.x += vertex[idx][0]
        wpose.position.y += vertex[idx][1]
        waypoints.append(wpose)

    # 标准Noetic调用，3参数，返回顺序 plan, fraction
    (plan, fraction) = arm.compute_cartesian_path(waypoints, 0.01, 0.0)
    rospy.loginfo("覆盖率: %.2f %%", fraction * 100)

    if fraction >= 0.95:
        rospy.loginfo("✅ 五角星规划成功！")
        display_traj = DisplayTrajectory()
        display_traj.trajectory_start = robot.get_current_state()
        display_traj.trajectory.append(plan)
        display_pub.publish(display_traj)

        marker = Marker()
        marker.header.frame_id = "panda_link0"
        marker.header.stamp = rospy.Time.now()
        marker.type = Marker.LINE_STRIP
        marker.action = Marker.ADD
        marker.scale.x = 0.005
        marker.color.r = 0.0
        marker.color.g = 1.0
        marker.color.b = 0.0
        marker.color.a = 1.0
        for wp in waypoints:
            marker.points.append(wp.position)
        marker_pub.publish(marker)

        rospy.loginfo("👉 回车执行")
        input()
        arm.execute(plan, wait=True)
        rospy.loginfo("✅ 执行完成")
    else:
        rospy.logerr("❌ 覆盖率不足，请缩小r")

if __name__ == "__main__":
    main()

