// Definition for a pair
// class Pair {
//     int key;
//     String value;
//
//     Pair(int key, String value) {
//         this.key = key;
//         this.value = value;
//     }
// }
public class Solution {
    public List<List<Pair>> insertionSort(List<Pair> pairs) {
        List<List<Pair>> res = new ArrayList<>();
        for (int i = 0; i < pairs.size(); ++i) {
            Pair curr = pairs.get(i);
            int currentKey = curr.key;
            for (int j = i - 1; j >= 0; --j) {
                Pair compare = pairs.get(j);
                if (currentKey < compare.key) {
                    swap(pairs, j + 1, j);
                } else {
                    break;
                }
            }
            res.add(new ArrayList<>(pairs));
        }
        return res;
    }
    public void swap(List<Pair> pairs, int i, int j) {
        Pair temp = pairs.get(i);
        pairs.set(i, pairs.get(j));
        pairs.set(j, temp);
    }
}
