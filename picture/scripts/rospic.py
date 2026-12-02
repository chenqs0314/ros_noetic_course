#!/usr/bin/env python3
import rospy
import cv2
import numpy as np
from cv_bridge import CvBridge, CvBridgeError
from sensor_msgs.msg import Image

class RosPic:
    def __init__(self):
        rospy.init_node("ros_bridge_pic")
        self.bridge = CvBridge()
        self.pub = rospy.Publisher("/cvbridge_image", Image, queue_size=5)
        rate = rospy.Rate(2)

        # 内存直接生成图片，不用导入文件
        img = np.zeros((256, 256, 3), dtype=np.uint8)
        cv2.circle(img, (128, 128), 80, (180, 120, 100), -1)
        cv2.putText(img, "ROS cv_bridge", (30, 230),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

        while not rospy.is_shutdown():
            try:
                msg = self.bridge.cv2_to_imgmsg(img, "bgr8")
                self.pub.publish(msg)
                rospy.loginfo("✅ 发布图像成功")
            except CvBridgeError as e:
                rospy.logerr(f"cv_bridge error: {e}")
            rate.sleep()

if __name__ == "__main__":
    try:
        RosPic()
    except rospy.ROSInterruptException:
        pass
    cv2.destroyAllWindows()

