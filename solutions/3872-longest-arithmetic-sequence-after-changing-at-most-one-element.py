            if i == 0:
                ans = max(ans, right[1] + 1)
                continue

            if i == n - 1:
                ans = max(ans, left[n - 2] + 1)
                continue

            # Extend from left or right
            ans = max(ans, left[i - 1] + 1)
            ans = max(ans, right[i + 1] + 1)

            # Connect both sides
            diff = nums[i + 1] - nums[i - 1]

            if diff % 2 == 0:
                d = diff // 2

                l = 1
                r = 1

                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    l = left[i - 1]

                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    r = right[i + 1]

                ans = max(ans, l + 1 + r)

        return min(ans, n)
