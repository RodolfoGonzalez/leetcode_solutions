class Solution(object):
    def validMountainArray(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        if(len(arr) < 3):
            return False
        holder = 0
        increasing = True;
        flipped = False;
        for i in range(len(arr)):
            if(i == 0):
                holder = arr[i]
                continue
            elif(holder == arr[i]):
                return False
            elif(i == 1):
                if(holder > arr[i]):
                    return False
                else:
                    holder = arr[i]
                    continue
            elif(holder < arr[i] and increasing == True and flipped == False):
                holder = arr[i]
                continue
            elif(holder > arr[i] and increasing == True and flipped == False ):
                holder = arr[i]
                flipped = True
                increasing = False
                continue
            elif(holder < arr[i] and increasing == False and flipped == True):
                return False
            elif(holder > arr[i] and increasing == False and flipped == True):
                holder = arr[i]
                continue

        if(flipped == False):
            return False
        elif(flipped == True and increasing == False):
            return True
        else:
            return False
