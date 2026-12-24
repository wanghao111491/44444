
from functools import reduce

# def add_tasks(first, tasks=None, *others):
#     if tasks is None:
#         tasks = []
#     tasks.append(first)
#     for item in others:
#         tasks.append(item)
#     return tasks

# list1 = add_tasks("开晨会")
# print(list1)

# list2 = add_tasks("写周报", ["复盘", "面试"], "报销", "团建")
# print(list2)

# print(list1)






# def restock(shelf, **incoming):
#     result = shelf.copy()  # 浅拷贝
#     for name, value in incoming.items():
#         if name in result:
#             result[name] += value
#         else:
#             result[name] = value
#     return result

# shelf = {"pen": 10, "notebook": [3, 4]}
# filled = restock(shelf, pen=6, notebook=[7], ruler="缺货")
# print(filled)

# print(len(filled))
# print(filled.get("eraser", "没找到"))








# def split_groups(members):
#     mid = len(members) // 2
#     return members[:mid], members[mid:]

# squad = ["张三", "李四", "王五", "赵六", "钱七", "孙八"]
# group_a, group_b = split_groups(squad)
# print(group_a, group_b)

# def locate_rounds(log, target):
#     positions = []
#     for i, val in enumerate(log):
#         if val == target:
#             positions.append(i)
#     return positions

# rounds = [90, 88, 90, 75, 90]
# hits = locate_rounds(rounds, 90)
# print(hits)

# combined = group_b + [len(hits)]
# print(combined)





# 任务 1：展开嵌套清单
# 实现函数 unfold_layers，接收一个可能多层嵌套的列表（如 [7, [8, 9], [[10], 11]]），
# 把所有元素摊平成一维列表返回（如 [7, 8, 9, 10, 11]）。
# def ufold_layers(nested_list):
#     result = []
#     for item in nested_list:
#         if isinstance(item, list):
#             result.extend(unfold_layers(item))  # 递归展开嵌套列表
#         else:
#             result.append(item)
#     return result






# 实现函数 build_chain，接收一个列表或元组，把它转换成链式嵌套字典返回。
# def build_chain(sequence):
#     if not sequence:
#         return {}
#     i,*h = sequence
#     return {"value": i, "next": build_chain(h)}

# print(build_chain([1, 2, 3]))


#实现函数 combine_settings，接收数量不定的字典参数，把它们合并成一个大字典。
# 合并规则：取并集；若键撞车，后传入的值覆盖先传入的值（浅合并即可）。
# def combine_settings(*dicts):
#     result = {}
#     for d in dicts:
#         result.update(d)
#         return result









# 基于下面这份超市商品数据完成练习。
goods = [
    {"title": "红富士苹果", "brand": "绿洲农场", "price": 12.9, "stock": 300},
    {"title": "赣南脐橙", "brand": "绿洲农场", "price": 9.9, "stock": 450},
    {"title": "海南香蕉", "brand": "绿洲农场", "price": 6.5, "stock": 800},
    {"title": "阳光玫瑰葡萄", "brand": "绿洲农场", "price": 29.9, "stock": 150},
    {"title": "库尔勒香梨", "brand": "绿洲农场", "price": 11.5, "stock": 260},
    {"title": "沙瓤西瓜", "brand": "绿洲农场", "price": 15.8, "stock": 120},
    {"title": "樱桃小番茄", "brand": "绿洲农场", "price": 13.9, "stock": 240},
    {"title": "盒装蓝莓", "brand": "绿洲农场", "price": 39.9, "stock": 80},
    {"title": "水仙芒", "brand": "绿洲农场", "price": 14.8, "stock": 230},
    {"title": "东北大米", "brand": "金穗粮油", "price": 59, "stock": 200},
    {"title": "有机小米", "brand": "金穗粮油", "price": 15, "stock": 180},
    {"title": "压榨花生油", "brand": "金穗粮油", "price": 89, "stock": 90},
    {"title": "高筋面粉", "brand": "金穗粮油", "price": 22, "stock": 160},
    {"title": "荞麦挂面", "brand": "金穗粮油", "price": 18, "stock": 210},
    {"title": "即食燕麦片", "brand": "金穗粮油", "price": 21, "stock": 190},
    {"title": "厄瓜多尔白虾", "brand": "蓝海水产", "price": 49.9, "stock": 85},
    {"title": "鲜活鲈鱼", "brand": "蓝海水产", "price": 25, "stock": 60},
    {"title": "带鱼段", "brand": "蓝海水产", "price": 19.9, "stock": 140},
    {"title": "冷冻扇贝肉", "brand": "蓝海水产", "price": 35, "stock": 75},
    {"title": "头水紫菜", "brand": "蓝海水产", "price": 8.5, "stock": 300},
    {"title": "每日鲜牛奶", "brand": "晨光乳业", "price": 13.9, "stock": 400},
    {"title": "老酸奶", "brand": "晨光乳业", "price": 8.5, "stock": 350},
    {"title": "动物黄油", "brand": "晨光乳业", "price": 32, "stock": 110},
    {"title": "芝士片", "brand": "晨光乳业", "price": 26, "stock": 150},
    {"title": "纯羊奶", "brand": "晨光乳业", "price": 19.9, "stock": 90},
    {"title": "高原水牛奶", "brand": "晨光乳业", "price": 15.9, "stock": 130},
    {"title": "原味瓜子", "brand": "久久零食", "price": 11, "stock": 260},
    {"title": "琥珀核桃仁", "brand": "久久零食", "price": 25, "stock": 130},
    {"title": "芒果干", "brand": "久久零食", "price": 16.9, "stock": 170},
    {"title": "香辣豆皮", "brand": "久久零食", "price": 5.5, "stock": 600},
    {"title": "蜜汁猪肉脯", "brand": "久久零食", "price": 28, "stock": 95},
    {"title": "海苔卷", "brand": "久久零食", "price": 9.9, "stock": 280},
    {"title": "开口板栗仁", "brand": "久久零食", "price": 19, "stock": 145},
    {"title": "天然矿泉水", "brand": "山泉饮品", "price": 24, "stock": 1000},
    {"title": "白桃气泡水", "brand": "山泉饮品", "price": 45, "stock": 300},
    {"title": "鲜榨橙汁", "brand": "山泉饮品", "price": 12, "stock": 220},
    {"title": "冷萃咖啡液", "brand": "山泉饮品", "price": 39, "stock": 130},
    {"title": "蜂蜜柚子茶", "brand": "山泉饮品", "price": 29, "stock": 160},
    {"title": "椰子水", "brand": "山泉饮品", "price": 10.9, "stock": 260},
    {"title": "柠檬茶", "brand": "山泉饮品", "price": 8.8, "stock": 320},
]
# 充分运用本章学过的 lambda 表达式与内置高阶函数，完成下面的任务：
# 1. 按单价从低到高排序
a=sorted(goods,key=lambda x:x["price"])
# 2. 按单价从高到低排序
b=sorted(goods,key=lambda x:x["price"],reverse=True)
# 3. 按库存金额从低到高排序（库存金额 = 单价 × 库存数量）
c=sorted(goods,key=lambda x:x["price"]*x["stock"])
# 4. 找出"绿洲农场"的所有商品，得到一个字符串列表
d=list(filter(lambda x:x["brand"]=="绿洲农场",goods))
# 5. 找出单价最高的商品所属的品牌列表（字符串列表）
e=list(map(lambda x:x["brand"],filter(lambda x:x["price"]==max(goods,key=lambda x:x["price"])["price"],goods)))
# 6. 得到每个品牌的平均单价
f={}
brands=set(map(lambda x:x["brand"],goods))
for brand in brands:
    brand_goods=list(filter(lambda x:x["brand"]==brand,goods))
    f[brand]=reduce(lambda x,y:x+y,map(lambda x:x["price"],brand_goods))/len(brand_goods)



print(e)
print(f)