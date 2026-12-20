void main() {
    Password pw_seed = getSeed();
    String seed = pw_seed.seed;
    int passStart = pw_seed.passStart - 1;
    int passLen = pw_seed.passLen;

    String password = calculatePass(seed, passStart, passLen);
    System.out.printf("Password: %s\n", password);
}


private Password getSeed() {
    Path file = Path.of("word_pass.txt");
    Map<String, String> pw_data = new HashMap<>();

    try (BufferedReader br = Files.newBufferedReader(file, StandardCharsets.UTF_8)) {
        String line;
        while ((line = br.readLine()) != null) {
            String[] parts = line.split(": ", 2);
            if (parts.length == 2) {
                pw_data.put(parts[0].trim(), parts[1].trim());
            }
        }
    } catch (IOException e) {
        throw new UncheckedIOException("No se pudo leer word_pass.txt", e);
    }

    return new Password(
            pw_data.get("Seed"),
            Integer.parseInt(pw_data.get("Password start")),
            Integer.parseInt(pw_data.get("Password length"))
    );
}


private String calculatePass(String seed, Integer passStart, Integer passLen) {
    int maxLen = passStart + passLen;
    StringBuilder password = new StringBuilder(seed);
    int index = 0;
    int step = 1;

    if (seed.length() >= maxLen) {
        return seed.substring(passStart, passStart + passLen);
    }

    while (password.length() < maxLen) {
        String increasePass = new StringBuilder(password.substring(index, index + step)).reverse().toString();
        password.append(increasePass);
        index += 1;
        step += 1;
    }

    return password.substring(passStart, passStart + passLen);
}


public record Password(String seed, int passStart, int passLen) {}