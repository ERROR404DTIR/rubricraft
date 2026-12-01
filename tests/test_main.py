import unittest
from main import calculate

class RubriCraftTests(unittest.TestCase):
    def setUp(self):
        self.rubric={"title":"Report","criteria":[
            {"name":"Research","weight":60,"max_score":10},
            {"name":"Clarity","weight":40,"max_score":5}]}
    def test_weighted_score(self):
        result=calculate(self.rubric,{"Research":8,"Clarity":4})
        self.assertAlmostEqual(result["percentage"],80.0)
    def test_rejects_bad_weight_total(self):
        self.rubric["criteria"][0]["weight"]=50
        with self.assertRaises(ValueError): calculate(self.rubric,{"Research":8,"Clarity":4})
    def test_rejects_out_of_range_score(self):
        with self.assertRaises(ValueError): calculate(self.rubric,{"Research":11,"Clarity":4})
    def test_rejects_missing_score(self):
        with self.assertRaises(ValueError): calculate(self.rubric,{"Research":8})

if __name__=="__main__": unittest.main()
