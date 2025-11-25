import cv2
import matplotlib.pyplot as plt

def mostrar_imagenes(imagenes: list) -> list:
    plt.figure(figsize=((10, 7)))
    
    plt.subplot(3, 2, 1)
    plt.imshow(imagenes[0], cmap="gray")
    plt.axis("off")
    plt.title("iPhone")
    
    plt.subplot(3, 2, 2)
    plt.imshow(imagenes[1], cmap="gray")
    plt.axis("off")
    plt.title("MacBook")
    
    plt.subplot(3, 2, 3)
    plt.imshow(imagenes[2], cmap="gray")
    plt.axis("off")
    plt.title("Mochila")
    
    plt.subplot(3, 2, 4)
    plt.imshow(imagenes[3], cmap="gray")
    plt.axis("off")
    plt.title("Tienda")
        
    plt.subplot(3, 2, 5)
    plt.imshow(imagenes[4], cmap="gray")
    plt.axis("off")
    plt.title("Valla")
    
    plt.subplot(3, 2, 6)
    plt.imshow(imagenes[5], cmap="gray")
    plt.axis("off")
    plt.title("Logo")

metodos_nombres = {
    0: 'cv2.TM_SQDIFF',
    1: 'cv2.TM_SQDIFF_NORMED',
    2: 'cv2.TM_CCOEFF',
    3: 'cv2.TM_CCOEFF_NORMED',
    4: 'cv2.TM_CCORR',
    5: 'cv2.TM_CCORR_NORMED'
}
