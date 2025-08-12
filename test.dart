void main(List<String> args) {
  int number = 5000;
  if (args.isNotEmpty) {
    number = int.tryParse(args[0]) ?? 5000;
  }

  final sw1 = Stopwatch()..start();
  computePrime1(number);
  sw1.stop();

  final sw2 = Stopwatch()..start();
  computePrime2(number);
  sw2.stop();

  print("computePrime1=${sw1.elapsedMilliseconds}, computePrime2=${sw2.elapsedMilliseconds}");
}

void computePrime1(int count) {
  for (int i = 2; i <= count; i++) {
    int nonReminderCount = 2;
    for (int j = 3; j < i; j++) {
      if (i % j == 0) {
        nonReminderCount++;
        break;
      }
    }
    if (nonReminderCount == 2) {
      // It's a prime
    }
  }
}

void computePrime2(int count) {
  for (int i = 3; i <= count; i += 2) {
    int nonReminderCount = 2;
    for (int j = 3; j < i; j += 2) {
      if (i % j == 0) {
        nonReminderCount++;
        break;
      }
    }
    if (nonReminderCount == 2) {
      // It's a prime
    }
  }
}
