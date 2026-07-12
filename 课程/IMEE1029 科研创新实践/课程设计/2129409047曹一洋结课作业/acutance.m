clear; clc; % 清屏，清内存
A = imread('/Users/caoyiyang/Desktop/2129409047曹一洋结课作业/原图像.jpg'); % 读取图像
I = rgb2gray(A); % 转为灰度图像
[FP, thresh1] = edge(I, 'prewitt'); % 使用Prewitt算子
[FS, thresh2] = edge(I, 'sobel'); % 使用Sobel算子
[FL, thresh3] = edge(I, 'log'); % 使用拉普拉斯算子
figure;
subplot(2, 2, 1); imshow(I); title('原图像');
subplot(2, 2, 2); imshow(FP); title('Prewitt 算子');
subplot(2, 2, 3); imshow(FS); title('Sobel算子');
subplot(2, 2, 4); imshow(FL); title('拉普拉斯算子');