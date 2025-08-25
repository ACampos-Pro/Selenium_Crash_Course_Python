import unittest
from selenium import webdriver

driver = webdriver.Chrome()

driver.get('http://demostore.supersqa.com/')

cur_title = driver.title
excepted_title = 'Demo Store – SuperSQA'

if cur_title == excepted_title:
    print('Test Passed')
else:
    print('Test Failed')
    print(f'Expected title: {excepted_title}, but got: {cur_title}')
