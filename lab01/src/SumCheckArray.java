import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Scanner;

public class SumCheckArray {
    public static boolean[] getSumCheckArray(int[] array) {
        boolean[] result = new boolean[array.length];
        result[0] = false;
        result[1] = false;
        for (int i = 2; i < array.length; i++) {
            result[i] = (array[i] == array[i - 1] + array[i - 2]);
        }
        return result;
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        // Читаємо весь рядок, прибираємо [ ] та коми
        String line = scanner.nextLine().trim();
        scanner.close();

        line = line.replace("[", "").replace("]", "").replace(",", " ");
        String[] parts = line.trim().split("\\s+");

        int[] arr = new int[parts.length];
        for (int i = 0; i < parts.length; i++) {
            arr[i] = Integer.parseInt(parts[i]);
        }

        System.out.println(Arrays.toString(getSumCheckArray(arr)));
    }
}