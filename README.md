# shop_project — Django + DRF 练习项目

## 启动

```bash
pip install django djangorestframework
python manage.py migrate
python manage.py runserver
```

然后浏览器打开 http://127.0.0.1:8000/api/products/ — DRF 自带可视化界面,可以直接点按钮测接口。

## 已实现的端点

- `GET    /api/products/`          列出所有商品
- `POST   /api/products/`          创建商品 (body: {"name": "X", "price": "9.9", "stock": 10})
- `GET    /api/products/1/`        查看单个
- `PUT    /api/products/1/`        更新
- `DELETE /api/products/1/`        删除
- `GET    /api/products/?min_price=50`  按最低价过滤(已实现,参考用)
- `POST   /api/products/1/restock/`     补货 (body: {"amount": 20})

## 练习题(去 products/views.py 找 TODO / BUG 注释)

**练习 1**:在 `get_queryset` 里加对 `?in_stock=true` 的支持,只返回 stock > 0 的商品。
- 测试:`GET /api/products/?in_stock=true` 应该不包含 Pencil(stock=0)

**练习 2**:加对 `?search=xxx` 的支持,按 name 模糊匹配(大小写不敏感)。
- 提示:`name__icontains`
- 测试:`GET /api/products/?search=pen` 应该返回 Pen 和 Pencil

**练习 3(bug)**:`restock` 接口没校验 amount。
- 复现:`POST /api/products/1/restock/` body `{"amount": -9999}`,库存会变成负数
- 修复:amount < 0 时返回 400 错误,用 `Response({'error': '...'}, status=400)`

**练习 4(进阶)**:给 `ProductSerializer` 加一个计算字段 `is_in_stock`(布尔,stock > 0 时为 true),并在 fields 列表里加上它。
- 提示:`serializers.SerializerMethodField()` + `get_is_in_stock(self, obj)`

做完对着我之前讲的走读内容复盘一遍,整个 DRF 的肌肉记忆就建立起来了。
