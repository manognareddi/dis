Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a={"name":"manogna","city":"vij","mail":"manognareddy157@gmail.com"}
>>> a.get("name")
'manogna'
>>> a.copy()
{'name': 'manogna', 'city': 'vij', 'mail': 'manognareddy157@gmail.com'}
>>> a.get("city")
'vij'
>>> a.clear()
>>> a
{}
>>> b={}
>>> b.update({"mobileno":7702439506})
>>> b
{'mobileno': 7702439506}
>>> len(b)
1
>>> a={"year":2026,"name":"pooja","month":3,"name":"manogna"}
>>> print(a)
{'year': 2026, 'name': 'manogna', 'month': 3}
>>> a={"year":2026,"name":"pooja","month":3,"name":"manogna","name":"sravani"}
>>> print(a)
{'year': 2026, 'name': 'sravani', 'month': 3}
>>> a={"year":2026,"name":"pooja","month":3,"name":"manogna","name1":"sravani"}
>>> print(a)
{'year': 2026, 'name': 'manogna', 'month': 3, 'name1': 'sravani'}
>>> a={"idnos":[10,20,30],"name":["manu","balaji","bava","manogna"],"places":["vij","hyd","vig"]}
>>> print(a)
{'idnos': [10, 20, 30], 'name': ['manu', 'balaji', 'bava', 'manogna'], 'places': ['vij', 'hyd', 'vig']}
>>> a.keys()
dict_keys(['idnos', 'name', 'places'])
a.items()
dict_items([('idnos', [10, 20, 30]), ('name', ['manu', 'balaji', 'bava', 'manogna']), ('places', ['vij', 'hyd', 'vig'])])
a.values()
dict_values([[10, 20, 30], ['manu', 'balaji', 'bava', 'manogna'], ['vij', 'hyd', 'vig']])
