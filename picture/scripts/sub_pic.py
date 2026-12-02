#!/usr/bin/env python3
import rospy
import cv2
from cv_bridge import CvBridge, CvBridgeError
from sensor_msgs.msg import Image

def callback(img_msg):
    bridge = CvBridge()
    try:
        frame = bridge.imgmsg_to_cv2(img_msg, "bgr8")
        cv2.imshow("Subscriber Window", frame)
        cv2.waitKey(1)
        rospy.loginfo("✅ 订阅收到图像")
    except CvBridgeError as e:
        rospy.logerr(e)

if __name__ == "__main__":
    rospy.init_node("image_sub")
    rospy.Subscriber("/cvbridge_image", Image, callback)
    rospy.loginfo("订阅节点已启动，等待图像……")
    rospy.spin()
    cv2.destroyAllWindows()

