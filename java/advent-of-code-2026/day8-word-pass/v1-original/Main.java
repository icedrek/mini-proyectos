void main() {
    String seed = "abcde";
    Integer passStart = Integer.parseInt(IO.readln("Inicio Password: ")) - 1;
    Integer passLen = Integer.parseInt(IO.readln("Longitud Password: "));

    String password = calculatePass(seed, passStart, passLen);
    IO.println(password);
}

private String calculatePass(String seed, Integer passStart, Integer passLen) {
    int maxLen = passStart + passLen;
    StringBuilder password = new StringBuilder(seed);
    int index = 0;
    int step = 1;

    if (seed.length() >= maxLen) {
        return seed;
    }

    while (password.length() < maxLen) {
        String increasePass = new StringBuilder(password.substring(index, index + step)).reverse().toString();
        password.append(increasePass);
        index += 1;
        step += 1;
    }

    return password.substring(passStart, passStart + passLen);
}

