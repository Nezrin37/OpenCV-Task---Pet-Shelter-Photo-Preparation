# Pet Shelter Photo Preparation Using OpenCV

## Project Overview

This project demonstrates basic image processing techniques using Python, OpenCV and NumPy. A cat image is used to explore image loading, grayscale conversion, resizing, blurring, edge detection and NumPy image creation.

The main objective is to understand how images can be prepared and processed before being used in machine learning applications.

## Technologies Used

- Python
- OpenCV
- NumPy
- VS Code

## Project Structure

```text
Nezrin_pet_photo_preparation/
│
├── cat.jpg
├── Reading_and_Inspecting.py
├── Grayscale_and_Resizing.py
├── Blur_and_Edges.py
├── Numpy_Images.py
├── README.md
│
└── outputs/
    ├── grayscale.jpg
    ├── resized_100.jpg
    ├── resized_300.jpg
    ├── resized_600.jpg
    ├── blur_3.jpg
    ├── blur_9.jpg
    ├── blur_21.jpg
    ├── canny_edges1.jpg
    ├── canny_edges2.jpg
    ├── canny_edges3.jpg
    ├── diagonal_edges.jpg
    ├── black_image.jpg
    └── white_image.jpg
```

## Questions and Observations

### Q1. Loading Colour and Grayscale Images

The image was loaded in both colour and grayscale using `cv.imread()`.

- A colour image has three channels: Blue, Green and Red (BGR).
- A grayscale image has only one channel representing brightness intensity.

The colour image shape contains three values (height, width and channels), whereas the grayscale image shape contains only height and width.

### Q2. Accessing Pixel Values

Pixel values were accessed using:

```python
img[100,150]
grayscale[100,150]
```

The colour image returned:

```text
[124 145 160]
```

These values represent Blue = 124, Green = 145 and Red = 160.

The grayscale image returned:

```text
147
```

A grayscale image contains only one intensity value for each pixel, ranging from 0 (black) to 255 (white).

### Q3. Handling an Incorrect Image Filename

If OpenCV cannot find or read an image, `cv.imread()` returns `None`.

Trying to access the shape of `None` causes an error because it is not a valid image.

This can be handled using a condition:

```python
if img is None:
    print("Image not found")
else:
    print("Image has been loaded successfully")
```

This ensures that image operations are performed only when the image is loaded successfully.

### Q4. Resizing Images

The original image was resized into three different dimensions:

- 100 × 100
- 300 × 300
- 600 × 600

**Observations:**

- The 100 × 100 image loses more visible details.
- The 300 × 300 image provides a balanced size and quality.
- The 600 × 600 image appears larger, but enlargement does not create additional original details.

**Conclusion:**

I would choose 300 × 300 for a model because it provides a good balance between image quality and processing time.

### Q5. Resizing with a Different Aspect Ratio

The image was resized to 500 × 100.

**Observation:**

The image looks stretched and compressed because its original aspect ratio is not maintained during resizing.

Changing the aspect ratio affects the appearance of the subject and can also affect the quality of images used for machine learning.

### Q6. Gaussian Blur

Gaussian blur was applied using three different kernel sizes:

- (3,3)
- (9,9)
- (21,21)

**Observations:**

- (3,3) produces a slight blur and preserves most details.
- (9,9) produces a moderate blur.
- (21,21) produces a much stronger blur, removing more fine details.

**Conclusion:**

As the kernel size increases, the image becomes more blurred and fine details become less visible.

### Q7. Canny Edge Detection with Different Thresholds

Canny edge detection was performed using three threshold combinations:

- (50,100)
- (100,200)
- (200,300)

**Observation:**

As the threshold values increase, fewer edges are detected because the detection becomes stricter.

Lower thresholds detect more details, while higher thresholds mainly detect stronger edges.

### Q8. Canny Edge Detection on Original and Blurred Images

Canny edge detection was applied to both the original grayscale image and the blurred grayscale image.

**Observation:**

The original image shows more detailed edges, while the blurred image shows fewer edges.

**Conclusion:**

Applying Gaussian blur before Canny edge detection helps remove small details and noise, resulting in cleaner and less detailed edge detection.

### Q9. Creating Black and White Images Using NumPy

Two images of size 200 × 200 were created using NumPy.

- `np.zeros()` was used to create a black image with pixel values of 0.
- `np.ones() * 255` was used to create a white image with pixel values of 255.

The data type `np.uint8` was used because image pixel values are represented as 8-bit unsigned integers ranging from 0 to 255.

### Q10. Creating a Diagonal-Line Image Using NumPy

The `np.eye()` function was used to create a 200 × 200 identity matrix.

The matrix contains ones along the main diagonal and zeros everywhere else.

The array was multiplied by 255 to create a white diagonal line on a black background.

Canny edge detection was then applied to identify the edges of the diagonal line.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
```

### 2. Navigate to the Project Folder

```bash
cd Nezrin_pet_photo_preparation
```

### 3. Install the Required Libraries

```bash
pip install opencv-python numpy
```

### 4. Run the Python Files

Run each Python file separately:

```bash
python Reading_and_Inspecting.py
```

```bash
python Grayscale_and_Resizing.py
```

```bash
python Blur_and_Edges.py
```

```bash
python Numpy_Images.py
```

The processed images are saved in the `outputs` folder.

## Conclusion

Through this project, I gained practical experience with basic image processing techniques using OpenCV and NumPy.

I learned how to load and inspect images, convert colour images to grayscale, resize images, apply Gaussian blur, perform Canny edge detection and create simple images using NumPy.

These techniques provide a foundation for understanding image preprocessing in computer vision and machine learning.
