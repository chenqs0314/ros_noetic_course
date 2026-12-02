#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

def talker():
    pub = rospy.Publisher("chatter", String, queue_size=10)
    rospy.init_node("talker", anonymous=False)
    rate = rospy.Rate(1)
    while not rospy.is_shutdown():
        rospy.loginfo("hello ros")
        pub.publish("hello ros")
        rate.sleep()

if __name__ == "__main__":
    try:
        talker()
    except rospy.ROSInterruptException:
        pass

