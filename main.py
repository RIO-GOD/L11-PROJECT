import cv2

def apply_color_filter(image,filter_type):
    filtered_image=image.copy()
    if filter_type== "purple tint":
        filtered_image[:,:,1]= 0
    elif filter_type == "light blue tint":
        filtered_image[:,:,2]= 0 #red channel set to 0
    elif filter_type == "yellow tint":
        filtered_image[:,:,0]= 0
    return filtered_image

image= cv2.imread("Eren.webp")
filter_type= "original"
print("Press the following keys to apply filters")
print("R-red tint")
print("B-blue tint")
print("G-yellow tint")
print("Q-quit")

while True:
    filtered_image= apply_color_filter(image,filter_type)
    cv2.imshow("filtered_image",filtered_image)
    key= cv2.waitKey(0) & 0xFF
    if key== ord("p"):
        filter_type= "purple tint"
    elif key== ord("l"):
        filter_type= "light blue tint"
    elif key==  ord("y"):
        filter_type= "yellow tint"
    elif key== ord("q"):
        print("Exiting...")
        break

cv2.destroyAllWindows()