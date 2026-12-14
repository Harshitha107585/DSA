class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        Map<Integer, Integer> numToIndex = new HashMap<>();
        
        for(int i = 0; i<nums.length; i++) {
            int exist = numToIndex.getOrDefault(nums[i], -1);
            
            if(exist >= 0) {
                if(k>= i - exist)
                    return true;
                else
                    numToIndex.put(nums[i], i);
            } else{
                numToIndex.put(nums[i], i);
            }                
        }
        return false;
    }
}