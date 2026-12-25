"""Red-object perception node for the LIMO ROS 2 simulation.

The node receives decoded RGB camera frames and publishes image-derived polygon
regions for sufficiently large, bright-red areas. Each output polygon uses the
camera frame's original header so downstream code can associate detections with
the exact sensor timestamp and coordinate frame.
"""

import rclpy
from rclpy.node import Node
from rclpy import qos

import cv2 as cv

from sensor_msgs.msg import Image
from geometry_msgs.msg import Polygon, PolygonStamped, Point32
from cv_bridge import CvBridge

class DetectorBasic(Node):
    """Detect large red regions and publish one polygon for each result.

    Camera pixels are thresholded directly in BGR byte representation. The
    resulting contours are filtered by area; their bounding rectangles are
    represented using two Point32 values in the existing Polygon message layout.

    Inputs:
        ``/limo/depth_camera_link/image_raw`` (``sensor_msgs/msg/Image``)

    Outputs:
        ``/object_polygon`` (``geometry_msgs/msg/PolygonStamped``)
    """

    visualisation = True

    def __init__(self):    
        """Initialize ROS interfaces and the detector's fixed image parameters."""
        super().__init__('detector_basic')
        self.bridge = CvBridge()

        # Pixel area is an intentionally small noise rejection threshold. It
        # does not estimate physical object size because calibration and depth
        # measurements are not used in this node.
        self.min_area_size = 100.0
        self.countour_color = (255, 255, 0) # cyan
        self.countour_width = 1 # in pixels

        self.object_pub = self.create_publisher(PolygonStamped, '/object_polygon', qos_profile=qos.qos_profile_parameters)
        self.image_sub = self.create_subscription(Image, '/limo/depth_camera_link/image_raw', 
                                                  self.image_color_callback, qos_profile=qos.qos_profile_sensor_data)
        
    def image_color_callback(self, data):
        """Convert a camera frame, find red contours and publish detections.

        Args:
            data: An Image message from the LIMO depth-camera link.

        The sensor-data QoS profile is suitable for frequently published camera
        samples. The parameters QoS profile is retained for publication
        compatibility with the node's existing interface.
        """
        bgr_image = self.bridge.imgmsg_to_cv2(data, "bgr8")

        # OpenCV represents pixels as B,G,R. This range selects low-blue,
        # low-green pixels whose red channel is at least 80.
        bgr_thresh = cv.inRange(bgr_image, (0, 0, 80), (50, 50, 255))

        # RETR_TREE is retained for API compatibility; the implementation
        # processes every returned contour regardless of its hierarchy.
        bgr_contours, _ = cv.findContours( bgr_thresh,
            cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)

        detected_objects = []
        for contour in bgr_contours:
            area = cv.contourArea(contour)
            # Pixel area is used instead of physical size, as no depth or camera
            # calibration is available in this processing stage.
            if area > self.min_area_size:
                bbx, bby, bbw, bbh = cv.boundingRect(contour)
                detected_objects.append(Polygon(points = [Point32(x=float(bbx), y=float(bby)), Point32(x=float(bbw), y=float(bbh))]))
                if self.visualisation:
                    cv.rectangle(bgr_image, (bbx, bby), (bbx+bbw, bby+bbh), self.countour_color,  self.countour_width)

        # Reusing data.header preserves the source frame and timestamp.
        for polygon in detected_objects:
            self.object_pub.publish(PolygonStamped(polygon=polygon, header=data.header))

        # The GUI pair makes the threshold and bounding rectangles observable.
        # Rendering requires a desktop display even though processing can continue
        # in a headless process.
        if self.visualisation:
            cv.imshow("colour image", bgr_image)
            cv.imshow("detection mask", bgr_thresh)
            cv.waitKey(1)

def main(args=None):
    """Create the detector node, process callbacks until shutdown and clean up."""
    rclpy.init(args=args)
    detector_basic = DetectorBasic()
    
    rclpy.spin(detector_basic)
    
    detector_basic.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()