import numpy as np
def cambia_color_normal(color, img_bin):
    filas = img_bin.shape[0]
    col = img_bin.shape[1]
    img_color=np.zeros((filas,col,3),dtype=np.uint8)
    for i in range(0,filas,1):
        for j in range(0,col,1):
            if(img_bin[i][j]==255):
                img_color[i][j]=color
    return img_color

def cambia_color_numpy(color,mascara):
    filas=mascara.shape[0]
    col = mascara.shape[1]
    bgr = np.zeros((filas, col, 3), dtype=np.uint8)
    bgr[mascara == 255] = color
    return bgr