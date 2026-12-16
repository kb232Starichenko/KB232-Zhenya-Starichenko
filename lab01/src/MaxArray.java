import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class MaxArray {
    public static int max(int[] array) {
        int max = array[0];
        for (int i = 1; i < array.length; i++) {
            if (array[i] > max) {
                max = array[i];
            }
        }
        return max;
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
        System.out.println(max(arr));
    }
}