clc; clear; 
close all;

path = '/Users/caoyiyang/Desktop/2129409047曹一洋结课作业/'; 
file = [path, '原图像.jpg'];

if ~exist(file, 'file')
    error('文件 "%s" 不存在。', file);
end

I = imread(file);
J = im2bw(I);

figure(1);
subplot(121); imshow(I, []); title('原图');
subplot(122); imshow(abs(J), []); title('二值图像');

d0 = 50;
Gray = rgb2gray(I); % 将彩色图像转换为灰度图像以进行傅里叶变换
[M, N] = size(Gray);

img_f = fft2(double(Gray));
img_f = fftshift(img_f);

m_mid = floor(M/2);
n_mid = floor(N/2); 

h = zeros(M, N);
for i = 1:M
    for j = 1:N
        d = ((i - m_mid)^2 + (j - n_mid)^2);
        h(i,j) = exp(-(d) / (2 * (d0^2))); 
    end
end

img_lpf = h .* img_f;
img_lpf = ifftshift(img_lpf);
img_lpf = uint8(abs(ifft2(img_lpf)));

figure(2);
imshow(img_lpf); title('高斯低通滤波结果');