// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(int n) {
        long left=1,right=n;
        long bad=0;
        while(left<=right)
        {
            long mid=(left+right)/2;
            if(isBadVersion(mid)){bad=mid;right=mid-1;}
            else{left=mid+1;}
        }
        return bad;
    }
};