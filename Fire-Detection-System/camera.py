import cv2
class CameraManager:

    def __init__(self):       # camera ka saara hisaab kitaab isme rahega
        self.Isopen = False
        self.camera = None
        self.source = 0     # live webcam ke liye idhar zero daalo
        self.resolution = (0, 0)
        self.FPS = 0

    def open(self):                 # camera feed khul jayegi 
        self.camera = cv2.VideoCapture(self.source)
        if not self.camera.isOpened():
            return
        self.Isopen = True
        self.resolution = (
            int(self.camera.get(cv2.CAP_PROP_FRAME_WIDTH)),
            int(self.camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
        )
        self.FPS = self.camera.get(cv2.CAP_PROP_FPS)

    def read_frame(self):                
        ret, frame = self.camera.read()     
        return ret, frame

    def close(self):               # This simply closes the camera, freeing up resources
        if self.camera is not None:
            self.camera.release()

        cv2.destroyAllWindows()          
        self.Isopen = False

    def giveMeTheFrame(self):     # This is merely the read_frame() function wrapper just to keep things official and not let anyone access read_frame() recklessly

        return self.read_frame()
    
    

            

#=========================== I MADE THIS FUNCTION FOR TESTING ================================


    # def start(self):       # just a method to automate the upper three necessary function
    #     self.open()
    #     while True:
    #         if not self.read_frame()[0]:       # basically the first thing returned by read_frame method (ret [boolean value])
    #             break
    #         cv2.imshow("window", cv2.cvtColor(self.read_frame()[1],cv2.COLOR_BGR2GRAY))      # second thing returned by read_frame (the actual frame)
    #         if cv2.waitKey(1)==ord('q'):        # waitKey(...x...), here, x is the time in miliseconds to wait before destroying cv2 windows {0->infinite time}
    #             break         # checks, whether after 1 milisecond of showing result, whether user enters a specific key (aka q) to delete all windows
    #     self.close()

