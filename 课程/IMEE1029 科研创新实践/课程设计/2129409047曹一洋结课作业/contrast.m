clc; clear; % 清屏，清内存
PS = imread('/Users/caoyiyang/Desktop/2129409047曹一洋结课作业/原图像.jpg'); % 读取图像
imshow(PS); title('输入原图像'); % 显示原图像
[m, n] = size(PS);
GP = zeros(1, 256); % 初始化灰度直方图
for k = 0:255
    GP(k + 1) = length(find(PS == k)) / (m * n);
end
figure; bar(0:255, GP, 'g')
title('原图直方图');
xlabel('灰度值'); ylabel('出现概率');
S1 = zeros(1, 256);
for i = 1:256
    for j = 1:i
        S1(i) = GP(j) + S1(i);
    end
end
S2 = round((S1 * 256) + 0.5);
for i = 1:256
    GPeq(i) = sum(GP(find(S2 == i)));
end
figure; bar(0:255, GPeq, 'b');
title('均衡化后直方图');
xlabel('灰度值'); ylabel('出现概率');
PA = PS;
for i = 0:255
    PA(find(PS == i)) = S2(i + 1);
end
figure; imshow(PA);
title('均衡化后图像');