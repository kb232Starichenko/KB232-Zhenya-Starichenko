import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class MaxSequence {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        int max = Integer.MIN_VALUE;

        while (scanner.hasNextInt()) {
            int value = scanner.nextInt();
            if (value == 0) {
                break; // 0 означає кінець послідовності
            }
            if (value > max) {
                max = value;
            }
        }

        scanner.close();
        System.out.println(max);
    }
}