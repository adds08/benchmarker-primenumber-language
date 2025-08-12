package main

import (
	"fmt"
	"os"
	"strconv"
	"time"
)

func computePrime1(count int) {
	for i := 2; i <= count; i++ {
		nonReminderCount := 2
		for j := 3; j < i; j++ {
			if i%j == 0 {
				nonReminderCount++
				break
			}
		}
		if nonReminderCount == 2 {
			// It's a prime
		}
	}
}

func computePrime2(count int) {
	for i := 3; i <= count; i += 2 {
		nonReminderCount := 2
		for j := 3; j < i; j += 2 {
			if i%j == 0 {
				nonReminderCount++
				break
			}
		}
		if nonReminderCount == 2 {
			// It's a prime
		}
	}
}

func main() {
	number := 5000
	if len(os.Args) > 1 {
		if n, err := strconv.Atoi(os.Args[1]); err == nil {
			number = n
		}
	}

	start := time.Now()
	computePrime1(number)
	t1 := time.Since(start).Milliseconds()

	start = time.Now()
	computePrime2(number)
	t2 := time.Since(start).Milliseconds()

	fmt.Printf("computePrime1=%d, computePrime2=%d\n", t1, t2)
}
