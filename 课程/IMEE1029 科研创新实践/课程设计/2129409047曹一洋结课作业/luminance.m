close all; % 清理内存
A = imread('/Users/caoyiyang/Desktop/2129409047曹一洋结课作业/原图像.jpg'); % 读取图像
B = imadjust(A, [0.1 0.9], [0 1], 0.4); % 调整亮度
figure;
subplot(1, 2, 1), imshow(A); title('原图像');
subplot(1, 2, 2), imshow(B); title('亮度提升后的图像');