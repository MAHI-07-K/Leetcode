class Solution {
public:
   //1 3 6 10 15 21 28
    int numOfSubarrays(vector<int>& arr) {
        int res=0;
        for(int i=1;i<arr.size();i++){
            arr[i]+=arr[i-1];
        }
        int even=0,odd=0;
        for(int i=0;i<arr.size();i++){
            if(arr[i]&1){
                res+=even+1;
                res%= 1000000007;
                odd++;
            }
            else{
                res+=odd;
                even++;
            }
        }
        return res;
    }
};