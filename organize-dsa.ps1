$repo = "C:\Users\SHEKAR\leetcode-solutions\DSA"

$patterns = @{
    "1 Two Sum" = "Hashing"
    "3 Longest Substring Without Repeating Characters" = "Sliding-Window"
    "5 Longest Palindromic Substring" = "Other"
    "7 Reverse Integer" = "Other"
    "9 Palindrome Number" = "Two-Pointers"
    "11 Container With Most Water" = "Two-Pointers"
    "15 3Sum" = "Two-Pointers"
    "19 Remove Nth Node From End of List" = "Linked-List"
    "20 Valid Parentheses" = "Stack"
    "21 Merge Two Sorted Lists" = "Linked-List"
    "26 Remove Duplicates from Sorted Array" = "Two-Pointers"
    "42 Trapping Rain Water" = "Two-Pointers"
    "50 Pow(x, n)" = "Recursion"
    "83 Remove Duplicates from Sorted List" = "Linked-List"
    "104 Maximum Depth of Binary Tree" = "Trees"
    "125 Valid Palindrome" = "Two-Pointers"
    "141 Linked List Cycle" = "Two-Pointers"
    "143 Reorder List" = "Linked-List"
    "167 Two Sum II - Input Array Is Sorted" = "Two-Pointers"
    "206 Reverse Linked List" = "Linked-List"
    "209 Minimum Size Subarray Sum" = "Sliding-Window"
    "219 Contains Duplicate II" = "Sliding-Window"
    "234 Palindrome Linked List" = "Linked-List"
    "2643 Row With Maximum Ones" = "Arrays"
    "283 Move Zeroes" = "Two-Pointers"
    "2958 Length of Longest Subarray With at Most K Frequency" = "Sliding-Window"
    "3010 Divide an Array Into Subarrays With Minimum Cost I" = "Arrays"
    "3014 Minimum Number of Pushes to Type Word I" = "Arrays"
    "3477 Fruits Into Baskets II" = "Arrays"
    "3637 Trionic Array I" = "Arrays"
    "3658 GCD of Odd and Even Sums" = "Math"
    "3754 Concatenate Non-Zero Digits and Multiply by Sum I" = "Math"
    "3852 Smallest Pair With Different Frequencies" = "Hashing"
    "3884 First Matching Character From Both Ends" = "Two-Pointers"
    "3931 Check Adjacent Digit Differences" = "Arrays"
    "3932 Count K-th Roots in a Range" = "Binary-Search"
    "3936 Minimum Swaps to Move Zeros to End" = "Two-Pointers"
    "3945 Digit Frequency Score" = "Hashing"
    "3950 Exactly One Consecutive Set Bits Pair" = "Bit-Manipulation"
    "3959 Check Good Integer" = "Math"
    "3982 Sum of Integers with Maximum Digit Range" = "Math"
    "4014 Minimum Total Price After Applying Discounts" = "Arrays"
    "4015 Weighted Sum of a Tree" = "Trees"
    "4030 Check ASCII Palindromic" = "Two-Pointers"
    "4031 Find All Numbers Disappeared in an Array II" = "Arrays"
    "424 Longest Repeating Character Replacement" = "Sliding-Window"
    "438 Find All Anagrams in a String" = "Sliding-Window"
    "496 Next Greater Element I" = "Stack"
    "503 Next Greater Element II" = "Stack"
    "509 Fibonacci Number" = "Recursion"
    "523 Continuous Subarray Sum" = "Prefix-Sum"
    "525 Contiguous Array" = "Prefix-Sum"
    "560 Subarray Sum Equals K" = "Prefix-Sum"
    "567 Permutation in String" = "Sliding-Window"
    "643 Maximum Average Subarray I" = "Sliding-Window"
    "739 Daily Temperatures" = "Stack"
    "876 Middle of the Linked List" = "Linked-List"
    "901 Online Stock Span" = "Stack"
    "904 Fruit Into Baskets" = "Sliding-Window"
    "974 Subarray Sums Divisible by K" = "Prefix-Sum"
    "977 Squares of a Sorted Array" = "Two-Pointers"
}

foreach ($problem in $patterns.Keys) {
    $source = Join-Path $repo $problem
    $destinationFolder = Join-Path $repo $patterns[$problem]
    $destination = Join-Path $destinationFolder $problem

    if (Test-Path $source) {
        Move-Item -Path $source -Destination $destinationFolder
        Write-Host "Moved: $problem -> $($patterns[$problem])"
    }
    else {
        Write-Host "Not found: $problem"
    }
}