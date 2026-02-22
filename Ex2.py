import numpy as np
import sys

# קבלת קלט
if len(sys.argv) != 4:
    print("Usage: python color_convert.py R G B")
    sys.exit(1)

R = float(sys.argv[1])
G = float(sys.argv[2])
B = float(sys.argv[3])

# המרה ל-0-1
r = R / 255.0
g = G / 255.0
b = B / 255.0

#2
Cmax = max(r, g, b)
Cmin = min(r, g, b)
delta = Cmax - Cmin

# Hue
if delta == 0:
    H = 0
elif Cmax == r:
    H = 60 * (((g - b) / delta) % 6)
elif Cmax == g:
    H = 60 * (((b - r) / delta) + 2)
else:
    H = 60 * (((r - g) / delta) + 4)

# Saturation
S = 0 if Cmax == 0 else delta / Cmax

# Value
V = Cmax

print("Manual HSV:", H, S, V)

L = (Cmax + Cmin) / 2
if delta == 0:
    S_L = 0
else:
    S_L = delta / (1 - abs(2*L - 1))

print("Manual HSL:", H, S_L, L)
YCrCb
Y  = 0.299*R + 0.587*G + 0.114*B
Cb = 0.5*(B - Y)/(1-0.114)
Cr = 0.5*(R - Y)/(1-0.299)

print("Manual YCrCb:", Y, Cr, Cb)

#3
rgb_array = np.uint8([[[R, G, B]]])

# HSV
hsv_cv = cv2.cvtColor(rgb_array, cv2.COLOR_RGB2HSV)
print("OpenCV HSV:", hsv_cv[0,0])

# HSL (OpenCV משתמש ב-HLS)
hls_cv = cv2.cvtColor(rgb_array, cv2.COLOR_RGB2HLS)
print("OpenCV HLS:", hls_cv[0,0])

# YCrCb
ycrcb_cv = cv2.cvtColor(rgb_array, cv2.COLOR_RGB2YCrCb)
print("OpenCV YCrCb:", ycrcb_cv[0,0])