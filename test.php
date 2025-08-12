<?php
$number = $argv[1] ?? 5000;
$number = (int)$number;

function computePrime1($count) {
    for ($i = 2; $i <= $count; $i++) {
        $nonReminderCount = 2;
        for ($j = 3; $j < $i; $j++) {
            if ($i % $j == 0) {
                $nonReminderCount++;
                break;
            }
        }
        if ($nonReminderCount == 2) {
            // It's a prime
        }
    }
}

function computePrime2($count) {
    for ($i = 3; $i <= $count; $i += 2) {
        $nonReminderCount = 2;
        for ($j = 3; $j < $i; $j += 2) {
            if ($i % $j == 0) {
                $nonReminderCount++;
                break;
            }
        }
        if ($nonReminderCount == 2) {
            // It's a prime
        }
    }
}


$start = microtime(true);
computePrime1($number);
$t1 = (microtime(true) - $start) * 1000;

$start = microtime(true);
computePrime2($number);
$t2 = (microtime(true) - $start) * 1000;

echo "computePrime1=" . number_format($t1, 2, '.', '') . ", computePrime2=" . number_format($t2, 2, '.', '') . "\n";