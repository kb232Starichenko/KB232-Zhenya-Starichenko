import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class SumEven {
    public static int sum(int[] array) {
        if (array == null || array.length == 0) {
            return 0;
        }
        int sum = 0;
        for (int value : array) {
            if (value % 2 == 0) {
                sum += value;
            }
        }
        return sum;
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        System.out.print("Кількість елементів: ");
        int n = scanner.nextInt();
        int[] arr = new int[n];

        System.out.println("Введіть " + n + " чисел:");
        for (int i = 0; i < n; i++) {
            arr[i] = scanner.nextInt();
        }

        scanner.close();
        System.out.println(sum(arr));
    }
}