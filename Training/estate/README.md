# Real Estate

Odoo 20 房地产管理演示模块，用于课堂作业与演示。

## 功能

- **房源管理**：名称、类型、标签、邮编、可售日期、价格、居住面积、花园面积、总面积
- **报价管理**：一套房源可有多条买家报价，支持接受 / 拒绝
- **状态流转**：报价被接受后，房源状态自动变为 Offer Accepted，成交价自动写入；Sell 按钮完成成交，Cancel 按钮取消房源
- **自动计算**：总面积 = 居住面积 + 花园面积；最高报价 = 所有报价中的最高价
- **基础校验**：报价必须大于 0；成交价不得低于预期价的 80%
- **权限**：内部用户只读，Estate Manager 可增删改；管理员安装时自动加入该组

## 数据模型

| 模型 | 说明 |
|---|---|
| `real.estate` | 房源 |
| `estate.property.offer` | 买家报价 |
| `estate.property.type` | 房源类型 |
| `estate.property.tag` | 房源标签 |

## 安装

1. 将 `estate` 目录放入 Odoo 的 `addons_path`
2. 重启 Odoo 服务
3. 开发者模式下更新应用列表，搜索 **Real Estate** 并安装
4. 安装演示数据后会创建 House Number 1–13、3 种类型、4 个标签和 3 条报价

## 演示流程

1. 打开 **Real Estate → Properties**，进入 **House Number 11**
2. 在 **Offers** 页签中新增一条报价（买家、价格）
3. 打开报价，点击 **Accept**
   - 该报价变为 Accepted
   - House 11 变为 Offer Accepted，Selling Price 自动填为该报价金额
   - 同一房源的其他报价自动变为 Refused
4. 回到房源，点击 **Sell**，房源变为 Sold
5. 已成交的房源点击 **Cancel** 会被拒绝（业务规则）
6. 通过 **Real Estate → Offers** 查看所有房源的报价总表
7. 通过 **Real Estate → Configuration** 管理房源类型和标签

## 菜单结构

```
Real Estate
├── Properties
├── Offers
└── Configuration
    ├── Property Types
    └── Tags
```

## 说明

- 模块作者请在 `__manifest__.py` 中把 `author` 改成自己的名字
- 演示数据使用 `noupdate` 机制，升级时不会覆盖已修改的已有记录
