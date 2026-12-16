import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class AvgSequence {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        int sum = 0;
        int count = 0;

        while (scanner.hasNextInt()) {
            int value = scanner.nextInt();
            if (value == 0) {
                break; // 0 означає кінець послідовності
            }
            sum += value;
            count++;
        }

        scanner.close();
        System.out.println(sum / count);
    }
}