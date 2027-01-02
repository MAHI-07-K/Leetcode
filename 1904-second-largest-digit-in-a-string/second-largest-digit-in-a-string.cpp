class Solution {
public:
    int secondHighest(string s) {
       int first=-1,second=first;
       for(int i=0;i<s.size();i++){
        // cout<<'0'-s[i]<<endl;
        if('0'<=s[i]&&s[i]<='9'){
            int temp=s[i]-'0';
            if(first<temp){
                second=first;
                first=temp;
            }
            else if(second<temp and first!=temp){
                second=temp;
            }
        }
       } 
       return second;
    }
};