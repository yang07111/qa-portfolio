# 缺陷报告（Day 1 填写）

> 目标：3 条。没有真实被测系统时，可基于 SauceDemo 或 Restful Booker 找真实问题；不要编造。

## BUG-001

- 标题：problem_user 商品列表图片全部加载失败
- 环境：Windows11，Edge，https://www.saucedemo.com/
- 前置条件：使用problem_user/secret_sauce登录
- 复现步骤：
  1.打开SauceDemo登录页
  2.输入problem_user/secret_sauce，点击login
  3.查看商品列表的6张商品图片
- 预期结果：每件商品显示对应图片
- 实际结果：6件商品图片全部显示为404占位图
- 严重程度：S3
- 优先级：P2
- 附件/证据：docs/images/bug1-images.png
- 备注/定位线索：standard_user 登录时图片正常，仅 problem_user 异常

## BUG-002

- 标题：空购物车仍可进入结算并生成 $0.00 订单
- 环境：Windows 11，Edge，https://www.saucedemo.com/
- 前置条件：使用 standard_user / secret_sauce 登录
- 复现步骤：
  1. 登录后将 Backpack 加入购物车
  2. 打开购物车，点击 Remove，使购物车为空
  3. 购物车为空时点击 Checkout
  4. 填写 First Name、Last Name、Postal Code，点击 Continue
  5. 在 Checkout: Overview 点击 Finish
- 预期结果：购物车为空时应禁止结算，并提示购物车为空
- 实际结果：仍可进入结算页，Overview 显示 Item total: $0、Total: $0.00；点击 Finish 后显示 Thank you for your order!
- 严重程度：S2
- 优先级：P1
- 附件/证据：docs/images/bug2-empty-checkout.png
- 备注/定位线索：standard_user 可复现，购物车空时 Checkout 按钮仍可点击

## BUG-003

- 标题：problem_user 商品价格排序不生效
- 环境：Windows 11，Edge，https://www.saucedemo.com/
- 前置条件：使用 problem_user / secret_sauce 登录
- 复现步骤：
  1. 登录 problem_user
  2. 在商品列表选择 Price (low to high)
  3. 查看商品顺序
- 预期结果：商品按价格从低到高排列（Onesie、Bike Light、Bolt T-Shirt、T-Shirt (Red)、Backpack、Fleece Jacket）
- 实际结果：顺序保持不变（Backpack、Bike Light、Bolt T-Shirt、Fleece Jacket、Onesie、T-Shirt (Red)）
- 严重程度：S2
- 优先级：P1
- 附件/证据：docs/images/bug3-sort.png
- 备注/定位线索：standard_user 排序正常，仅 problem_user 失效
