class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int r=0,c=matrix[0].size()-1,m=matrix.size();
        while(r<m && 0<=c){
            int val=matrix[r][c];
            if (val==target){
                return true;
            }
            else if (val>target){
                c--;
            }
            else{
                r++;
            }
        }
        return false;
    }
};