class twoSum:
    def __init__(self, input_array):
        self.arr = input_array

    def find_indices(self):
        diff_dict = {}
        index1 = 0
        index2 = 0
        tgt = int(input("What is your target number? "))
        for i in range(len(a)):
            diff_dict[tgt - a[i]] = i
            if a[i] in diff_dict.keys():
                index1 = diff_dict[a[i]]
                index2 = i
                break
        return index1, index2


a = [10, 20, 10, 40, 50, 60, 70]
sum_obj = twoSum(a)
ind1, ind2 = sum_obj.find_indices()

print("index1=" + str(ind1) + ", index2=" + str(ind2))