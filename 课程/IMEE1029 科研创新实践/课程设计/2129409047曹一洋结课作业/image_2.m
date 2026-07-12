clc; clear; 
close all; 

path = '/Users/caoyiyang/Desktop/2129409047曹一洋结课作业/'; 
file = [path, '原图像.jpg'];
H = imread(file); 

% 如果是彩色图像，将其转换为灰度图像
if length(size(H)) > 2
    H = rgb2gray(H); 
end

% 显示原图及其直方图
figure(1);
subplot(121); imshow(H); title('原图'); 
subplot(122); imhist(H); title('原图直方图');

% 直方图均衡化
figure(2);
H1 = histeq(H); 
subplot(121); imshow(H1); title('histeq 均衡后图'); 
subplot(122); imhist(H1); title('histeq 均衡后直方图');

% 均值滤波
H11 = fspecial('average', [11, 11]); % 设置均值滤波
Aver = imfilter(H1, H11, 'symmetric');

% 拉普拉斯滤波
mask = [-1 -1 -1; -1 8 -1; -1 -1 -1]; % 拉普拉斯滤波模板
Lap = imfilter(H1, mask, 'symmetric');

% 显示均值滤波和拉普拉斯滤波结果
figure(3);
subplot(121); imshow(Aver); title('均值滤波结果');
subplot(122); imshow(Lap); title('拉普拉斯滤波结果');