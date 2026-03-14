import numpy as np
from PIL import Image
Image.LOAD_TRUNCATED_IMAGES = True

pil_image = Image.open("C:/Users/jacob/Downloads/Images/Keys.jpg")
pix = pil_image.load()

for i in range(pil_image.size[0]):
    for j in range(pil_image.size[1]):
        sum = pix[i, j][0] + pix[i, j][1] + pix[i, j][2]
        pix[i, j] = (0, 0, 0) if sum < 255 * 3 - sum else (255, 255, 255)

pil_image.show()

# arr = np.array(pil_image)




# np arrays for our two colors
# white = np.ones(3) * 255
# white_sum = 3 * 255
# black = np.zeros(3)
# black_sum = 0

# line_num = 0
# for i in range(len(arr)):
#     for j in range(len(arr[i])):
#         black_diff = arr[i, j] - black
#         white_diff = white - arr[i, j]
#         arr[i, j] = black if np.sum(black_diff) < np.sum(white_diff) else white
#
#     line_num += 1
#     if line_num % 100 == 0:
#         print("100 done")

# new_image = im.fromarray(arr)
# new_image.show()

