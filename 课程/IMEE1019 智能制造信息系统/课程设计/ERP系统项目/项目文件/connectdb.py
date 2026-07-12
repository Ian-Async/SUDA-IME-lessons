import asyncio
import sqlite3
mutex_for_store = asyncio.Lock()


async def select_from_db(sql):
    # 建立与数据库的连接
    connect = sqlite3.connect('./erpdata.db')
    # 获取操作游标
    cursor = connect.cursor()
    # 执行 SQL 查询语句
    cursor.execute(sql)
    # 获取所有查询结果
    results = cursor.fetchall()
    # 提交事务
    connect.commit()
    # 关闭游标和连接
    cursor.close()
    connect.close()
    # 返回查询结果
    return results


async def exec_sql(sql):
    # 建立与数据库的连接
    connect = sqlite3.connect('./erpdata.db')
    # 获取操作游标
    cursor = connect.cursor()
    # 执行 SQL 语句
    cursor.execute(sql)
    # 提交事务
    connect.commit()
    # 关闭游标和连接
    cursor.close()
    connect.close()
    return


async def get_supply_available():
    supply_available = []
    # 查询库存表中不同的父物料名称
    sql_res = await select_from_db("""select DISTINCT inventory."父物料名称" from inventory""")
    for item in sql_res:
        if item[0] != "" and item[0] is not None:  # 确保物料名称不为空
            supply_available.append(item)
    return supply_available


async def get_store_available(): # 调用 select_from_db 函数执行查询并返回结果
    return await select_from_db("""select * from store""")
