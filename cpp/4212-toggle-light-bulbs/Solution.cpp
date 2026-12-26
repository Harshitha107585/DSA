class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        map<int,int>freq;
        for(int i : bulbs){
            freq[i]++;
        }
        vector<int>ans;
       for(auto x : freq){
           if(x.second %2 == 1){ans.push_back(x.first);}
       }
        return ans;
    }
};