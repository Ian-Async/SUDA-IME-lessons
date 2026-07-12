#include <opencv2/opencv.hpp>
#include <opencv2/imgproc.hpp>
#include <opencv2/highgui.hpp>
#include <opencv2/objdetect.hpp>
#include <iostream>

using namespace cv;
using namespace std;

// Function for geometric transformation (resizing the image)
Mat geometricTransform(const Mat& image) {
    Mat resizedImage;
    resize(image, resizedImage, Size(), 0.5, 0.5);
    return resizedImage;
}

// Function to enhance the contrast of the image
Mat enhanceImage(const Mat& image) {
    Mat enhancedImage;
    image.convertTo(enhancedImage, -1, 1.5, 0);  // Increase contrast by 1.5
    return enhancedImage;
}

// Function to adjust the face area
Mat adjustFace(Mat& image) {
    CascadeClassifier faceCascade("/path/to/haarcascade_frontalface_default.xml");
    if (faceCascade.empty()) {
        cerr << "Error loading face cascade\n";
        return image;
    }

    Mat gray;
    cvtColor(image, gray, COLOR_BGR2GRAY);
    vector<Rect> faces;
    faceCascade.detectMultiScale(gray, faces, 1.3, 5);

    for (const Rect& face : faces) {
        Mat faceROI = image(face);
        Mat enhancedFaceROI = enhanceImage(faceROI);
        enhancedFaceROI.copyTo(image(face));
    }

    return image;
}

int main() {
    string inputImagePath = "/Users/caoyiyang/Desktop/2129409047曹一洋/1-处理前.jpg";
    string outputImagePath = "/Users/caoyiyang/Desktop/2129409047曹一洋/1-处理后.jpg";

    Mat inputImage = imread(inputImagePath);
    if (inputImage.empty()) {
        cerr << "Error loading input image\n";
        return -1;
    }

    Mat processedImage = geometricTransform(inputImage);
    processedImage = adjustFace(processedImage);

    if (!imwrite(outputImagePath, processedImage)) {
        cerr << "Error saving output image\n";
        return -1;
    }

    cout << "Processed image saved to: " << outputImagePath << endl;
    return 0;
}