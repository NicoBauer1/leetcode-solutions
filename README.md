# LeetCode Solutions

by **Nico Bauer**

<img src=".github/contact.svg" alt="Contact: e-mail address as a picture" height="36">

My solutions to [LeetCode](https://leetcode.com/) problems in Python, database problems in SQL. I use this
repository to practise data structures, algorithms and writing correct code against the clock.

The starting point is LeetCode's study plan [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/), plus eleven
database problems of [SQL 50](https://leetcode.com/studyplan/top-sql-50/): every problem already has its folder, the
solution follows when I solve it.

## Structure

One folder per problem, named after the problem, with one file per solution:

```
Merge Strings Alternately/
    merge_strings_alternately.py
```

The head of each file holds the link to the problem, the topic, the idea of the solution in one or two sentences,
time and space complexity and the date. Below the solution are my own test cases.

## How I solve a problem

1. Set a timer: 15 minutes for Easy, 25 for Medium, 45 for Hard. When it ends without a solution, I read one, close it
   and write it again from an empty file.
2. Write down assumptions and two examples before coding.
3. Start with a correct solution, then make it efficient.
4. Test edge cases: empty input, one element, duplicates, the largest size.
5. Note approach, time and space complexity and the date in the file.
6. Solve it again from a blank file about two weeks later.

## Adding a problem

```
python tools/problems.py new 1 "Two Sum" --difficulty Easy --topic "Hash Map"
python tools/problems.py update
```

The second command rewrites the table below. A problem counts as solved when `Solved on:` in its file holds a date.

## Progress

<!-- progress:start -->
**Solved: 0 of 86** (Easy 0/27, Medium 0/59, Hard 0/0)

| No. | Problem | Difficulty | Topic | Solved on |
|---:|---|---|---|---|
| [1768](https://leetcode.com/problems/merge-strings-alternately/) | [Merge Strings Alternately](Merge%20Strings%20Alternately) | Easy | Array / String | – |
| [1071](https://leetcode.com/problems/greatest-common-divisor-of-strings/) | [Greatest Common Divisor of Strings](Greatest%20Common%20Divisor%20of%20Strings) | Easy | Array / String | – |
| [1431](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/) | [Kids With the Greatest Number of Candies](Kids%20With%20the%20Greatest%20Number%20of%20Candies) | Easy | Array / String | – |
| [605](https://leetcode.com/problems/can-place-flowers/) | [Can Place Flowers](Can%20Place%20Flowers) | Easy | Array / String | – |
| [345](https://leetcode.com/problems/reverse-vowels-of-a-string/) | [Reverse Vowels of a String](Reverse%20Vowels%20of%20a%20String) | Easy | Array / String | – |
| [151](https://leetcode.com/problems/reverse-words-in-a-string/) | [Reverse Words in a String](Reverse%20Words%20in%20a%20String) | Medium | Array / String | – |
| [238](https://leetcode.com/problems/product-of-array-except-self/) | [Product of Array Except Self](Product%20of%20Array%20Except%20Self) | Medium | Array / String | – |
| [334](https://leetcode.com/problems/increasing-triplet-subsequence/) | [Increasing Triplet Subsequence](Increasing%20Triplet%20Subsequence) | Medium | Array / String | – |
| [443](https://leetcode.com/problems/string-compression/) | [String Compression](String%20Compression) | Medium | Array / String | – |
| [283](https://leetcode.com/problems/move-zeroes/) | [Move Zeroes](Move%20Zeroes) | Easy | Two Pointers | – |
| [392](https://leetcode.com/problems/is-subsequence/) | [Is Subsequence](Is%20Subsequence) | Easy | Two Pointers | – |
| [11](https://leetcode.com/problems/container-with-most-water/) | [Container With Most Water](Container%20With%20Most%20Water) | Medium | Two Pointers | – |
| [1679](https://leetcode.com/problems/max-number-of-k-sum-pairs/) | [Max Number of K-Sum Pairs](Max%20Number%20of%20K-Sum%20Pairs) | Medium | Two Pointers | – |
| [643](https://leetcode.com/problems/maximum-average-subarray-i/) | [Maximum Average Subarray I](Maximum%20Average%20Subarray%20I) | Easy | Sliding Window | – |
| [1456](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) | [Maximum Number of Vowels in a Substring of Given Length](Maximum%20Number%20of%20Vowels%20in%20a%20Substring%20of%20Given%20Length) | Medium | Sliding Window | – |
| [1004](https://leetcode.com/problems/max-consecutive-ones-iii/) | [Max Consecutive Ones III](Max%20Consecutive%20Ones%20III) | Medium | Sliding Window | – |
| [1493](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/) | [Longest Subarray of 1's After Deleting One Element](Longest%20Subarray%20of%201's%20After%20Deleting%20One%20Element) | Medium | Sliding Window | – |
| [1732](https://leetcode.com/problems/find-the-highest-altitude/) | [Find the Highest Altitude](Find%20the%20Highest%20Altitude) | Easy | Prefix Sum | – |
| [724](https://leetcode.com/problems/find-pivot-index/) | [Find Pivot Index](Find%20Pivot%20Index) | Easy | Prefix Sum | – |
| [2215](https://leetcode.com/problems/find-the-difference-of-two-arrays/) | [Find the Difference of Two Arrays](Find%20the%20Difference%20of%20Two%20Arrays) | Easy | Hash Map / Set | – |
| [1207](https://leetcode.com/problems/unique-number-of-occurrences/) | [Unique Number of Occurrences](Unique%20Number%20of%20Occurrences) | Easy | Hash Map / Set | – |
| [1657](https://leetcode.com/problems/determine-if-two-strings-are-close/) | [Determine if Two Strings Are Close](Determine%20if%20Two%20Strings%20Are%20Close) | Medium | Hash Map / Set | – |
| [2352](https://leetcode.com/problems/equal-row-and-column-pairs/) | [Equal Row and Column Pairs](Equal%20Row%20and%20Column%20Pairs) | Medium | Hash Map / Set | – |
| [2390](https://leetcode.com/problems/removing-stars-from-a-string/) | [Removing Stars From a String](Removing%20Stars%20From%20a%20String) | Medium | Stack | – |
| [735](https://leetcode.com/problems/asteroid-collision/) | [Asteroid Collision](Asteroid%20Collision) | Medium | Stack | – |
| [394](https://leetcode.com/problems/decode-string/) | [Decode String](Decode%20String) | Medium | Stack | – |
| [933](https://leetcode.com/problems/number-of-recent-calls/) | [Number of Recent Calls](Number%20of%20Recent%20Calls) | Easy | Queue | – |
| [649](https://leetcode.com/problems/dota2-senate/) | [Dota2 Senate](Dota2%20Senate) | Medium | Queue | – |
| [2095](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/) | [Delete the Middle Node of a Linked List](Delete%20the%20Middle%20Node%20of%20a%20Linked%20List) | Medium | Linked List | – |
| [328](https://leetcode.com/problems/odd-even-linked-list/) | [Odd Even Linked List](Odd%20Even%20Linked%20List) | Medium | Linked List | – |
| [206](https://leetcode.com/problems/reverse-linked-list/) | [Reverse Linked List](Reverse%20Linked%20List) | Easy | Linked List | – |
| [2130](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | [Maximum Twin Sum of a Linked List](Maximum%20Twin%20Sum%20of%20a%20Linked%20List) | Medium | Linked List | – |
| [104](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | [Maximum Depth of Binary Tree](Maximum%20Depth%20of%20Binary%20Tree) | Easy | Binary Tree - DFS | – |
| [872](https://leetcode.com/problems/leaf-similar-trees/) | [Leaf-Similar Trees](Leaf-Similar%20Trees) | Easy | Binary Tree - DFS | – |
| [1448](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | [Count Good Nodes in Binary Tree](Count%20Good%20Nodes%20in%20Binary%20Tree) | Medium | Binary Tree - DFS | – |
| [437](https://leetcode.com/problems/path-sum-iii/) | [Path Sum III](Path%20Sum%20III) | Medium | Binary Tree - DFS | – |
| [1372](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/) | [Longest ZigZag Path in a Binary Tree](Longest%20ZigZag%20Path%20in%20a%20Binary%20Tree) | Medium | Binary Tree - DFS | – |
| [236](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | [Lowest Common Ancestor of a Binary Tree](Lowest%20Common%20Ancestor%20of%20a%20Binary%20Tree) | Medium | Binary Tree - DFS | – |
| [199](https://leetcode.com/problems/binary-tree-right-side-view/) | [Binary Tree Right Side View](Binary%20Tree%20Right%20Side%20View) | Medium | Binary Tree - BFS | – |
| [1161](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/) | [Maximum Level Sum of a Binary Tree](Maximum%20Level%20Sum%20of%20a%20Binary%20Tree) | Medium | Binary Tree - BFS | – |
| [700](https://leetcode.com/problems/search-in-a-binary-search-tree/) | [Search in a Binary Search Tree](Search%20in%20a%20Binary%20Search%20Tree) | Easy | Binary Search Tree | – |
| [450](https://leetcode.com/problems/delete-node-in-a-bst/) | [Delete Node in a BST](Delete%20Node%20in%20a%20BST) | Medium | Binary Search Tree | – |
| [841](https://leetcode.com/problems/keys-and-rooms/) | [Keys and Rooms](Keys%20and%20Rooms) | Medium | Graphs - DFS | – |
| [547](https://leetcode.com/problems/number-of-provinces/) | [Number of Provinces](Number%20of%20Provinces) | Medium | Graphs - DFS | – |
| [1466](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/) | [Reorder Routes to Make All Paths Lead to the City Zero](Reorder%20Routes%20to%20Make%20All%20Paths%20Lead%20to%20the%20City%20Zero) | Medium | Graphs - DFS | – |
| [399](https://leetcode.com/problems/evaluate-division/) | [Evaluate Division](Evaluate%20Division) | Medium | Graphs - DFS | – |
| [1926](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) | [Nearest Exit from Entrance in Maze](Nearest%20Exit%20from%20Entrance%20in%20Maze) | Medium | Graphs - BFS | – |
| [994](https://leetcode.com/problems/rotting-oranges/) | [Rotting Oranges](Rotting%20Oranges) | Medium | Graphs - BFS | – |
| [215](https://leetcode.com/problems/kth-largest-element-in-an-array/) | [Kth Largest Element in an Array](Kth%20Largest%20Element%20in%20an%20Array) | Medium | Heap / Priority Queue | – |
| [2336](https://leetcode.com/problems/smallest-number-in-infinite-set/) | [Smallest Number in Infinite Set](Smallest%20Number%20in%20Infinite%20Set) | Medium | Heap / Priority Queue | – |
| [2542](https://leetcode.com/problems/maximum-subsequence-score/) | [Maximum Subsequence Score](Maximum%20Subsequence%20Score) | Medium | Heap / Priority Queue | – |
| [2462](https://leetcode.com/problems/total-cost-to-hire-k-workers/) | [Total Cost to Hire K Workers](Total%20Cost%20to%20Hire%20K%20Workers) | Medium | Heap / Priority Queue | – |
| [374](https://leetcode.com/problems/guess-number-higher-or-lower/) | [Guess Number Higher or Lower](Guess%20Number%20Higher%20or%20Lower) | Easy | Binary Search | – |
| [2300](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/) | [Successful Pairs of Spells and Potions](Successful%20Pairs%20of%20Spells%20and%20Potions) | Medium | Binary Search | – |
| [162](https://leetcode.com/problems/find-peak-element/) | [Find Peak Element](Find%20Peak%20Element) | Medium | Binary Search | – |
| [875](https://leetcode.com/problems/koko-eating-bananas/) | [Koko Eating Bananas](Koko%20Eating%20Bananas) | Medium | Binary Search | – |
| [17](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | [Letter Combinations of a Phone Number](Letter%20Combinations%20of%20a%20Phone%20Number) | Medium | Backtracking | – |
| [216](https://leetcode.com/problems/combination-sum-iii/) | [Combination Sum III](Combination%20Sum%20III) | Medium | Backtracking | – |
| [1137](https://leetcode.com/problems/n-th-tribonacci-number/) | [N-th Tribonacci Number](N-th%20Tribonacci%20Number) | Easy | DP - 1D | – |
| [746](https://leetcode.com/problems/min-cost-climbing-stairs/) | [Min Cost Climbing Stairs](Min%20Cost%20Climbing%20Stairs) | Easy | DP - 1D | – |
| [198](https://leetcode.com/problems/house-robber/) | [House Robber](House%20Robber) | Medium | DP - 1D | – |
| [790](https://leetcode.com/problems/domino-and-tromino-tiling/) | [Domino and Tromino Tiling](Domino%20and%20Tromino%20Tiling) | Medium | DP - 1D | – |
| [62](https://leetcode.com/problems/unique-paths/) | [Unique Paths](Unique%20Paths) | Medium | DP - Multidimensional | – |
| [1143](https://leetcode.com/problems/longest-common-subsequence/) | [Longest Common Subsequence](Longest%20Common%20Subsequence) | Medium | DP - Multidimensional | – |
| [714](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | [Best Time to Buy and Sell Stock with Transaction Fee](Best%20Time%20to%20Buy%20and%20Sell%20Stock%20with%20Transaction%20Fee) | Medium | DP - Multidimensional | – |
| [72](https://leetcode.com/problems/edit-distance/) | [Edit Distance](Edit%20Distance) | Medium | DP - Multidimensional | – |
| [338](https://leetcode.com/problems/counting-bits/) | [Counting Bits](Counting%20Bits) | Easy | Bit Manipulation | – |
| [136](https://leetcode.com/problems/single-number/) | [Single Number](Single%20Number) | Easy | Bit Manipulation | – |
| [1318](https://leetcode.com/problems/minimum-flips-to-make-a-or-b-equal-to-c/) | [Minimum Flips to Make a OR b Equal to c](Minimum%20Flips%20to%20Make%20a%20OR%20b%20Equal%20to%20c) | Medium | Bit Manipulation | – |
| [208](https://leetcode.com/problems/implement-trie-prefix-tree/) | [Implement Trie (Prefix Tree)](Implement%20Trie%20%28Prefix%20Tree%29) | Medium | Trie | – |
| [1268](https://leetcode.com/problems/search-suggestions-system/) | [Search Suggestions System](Search%20Suggestions%20System) | Medium | Trie | – |
| [435](https://leetcode.com/problems/non-overlapping-intervals/) | [Non-overlapping Intervals](Non-overlapping%20Intervals) | Medium | Intervals | – |
| [452](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | [Minimum Number of Arrows to Burst Balloons](Minimum%20Number%20of%20Arrows%20to%20Burst%20Balloons) | Medium | Intervals | – |
| [739](https://leetcode.com/problems/daily-temperatures/) | [Daily Temperatures](Daily%20Temperatures) | Medium | Monotonic Stack | – |
| [901](https://leetcode.com/problems/online-stock-span/) | [Online Stock Span](Online%20Stock%20Span) | Medium | Monotonic Stack | – |
| [1581](https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/) | [Customer Who Visited but Did Not Make Any Transactions](Customer%20Who%20Visited%20but%20Did%20Not%20Make%20Any%20Transactions) | Easy | SQL: Basic Joins | – |
| [1661](https://leetcode.com/problems/average-time-of-process-per-machine/) | [Average Time of Process per Machine](Average%20Time%20of%20Process%20per%20Machine) | Easy | SQL: Basic Joins | – |
| [577](https://leetcode.com/problems/employee-bonus/) | [Employee Bonus](Employee%20Bonus) | Easy | SQL: Basic Joins | – |
| [570](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/) | [Managers with at Least 5 Direct Reports](Managers%20with%20at%20Least%205%20Direct%20Reports) | Medium | SQL: Basic Joins | – |
| [1934](https://leetcode.com/problems/confirmation-rate/) | [Confirmation Rate](Confirmation%20Rate) | Medium | SQL: Basic Joins | – |
| [1211](https://leetcode.com/problems/queries-quality-and-percentage/) | [Queries Quality and Percentage](Queries%20Quality%20and%20Percentage) | Easy | SQL: Basic Aggregate Functions | – |
| [1193](https://leetcode.com/problems/monthly-transactions-i/) | [Monthly Transactions I](Monthly%20Transactions%20I) | Medium | SQL: Basic Aggregate Functions | – |
| [596](https://leetcode.com/problems/classes-with-at-least-5-students/) | [Classes With at Least 5 Students](Classes%20With%20at%20Least%205%20Students) | Easy | SQL: Sorting and Grouping | – |
| [1164](https://leetcode.com/problems/product-price-at-a-given-date/) | [Product Price at a Given Date](Product%20Price%20at%20a%20Given%20Date) | Medium | SQL: Advanced Select and Joins | – |
| [1204](https://leetcode.com/problems/last-person-to-fit-in-the-bus/) | [Last Person to Fit in the Bus](Last%20Person%20to%20Fit%20in%20the%20Bus) | Medium | SQL: Advanced Select and Joins | – |
| [1321](https://leetcode.com/problems/restaurant-growth/) | [Restaurant Growth](Restaurant%20Growth) | Medium | SQL: Subqueries | – |
<!-- progress:end -->

---

The problem statements belong to LeetCode and are only linked here.
