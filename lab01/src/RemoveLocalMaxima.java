import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Scanner;

public class RemoveLocalMaxima {
    public static int[] removeLocalMaxima(int[] array) {
        int n = array.length;
        boolean[] remove = new boolean[n];

        // Перевіряємо крайній лівий елемент
        if (array[0] > array[1]) {
            remove[0] = true;
        }

        // Перевіряємо крайній правий елемент
        if (array[n - 1] > array[n - 2]) {
            remove[n - 1] = true;
        }

        // Перевіряємо внутрішні елементи
        for (int i = 1; i < n - 1; i++) {
            if (array[i] > array[i - 1] && array[i] > array[i + 1]) {
                remove[i] = true;
            }
        }

        // Підраховуємо, скільки елементів залишиться
        int count = 0;
        for (boolean r : remove) {
            if (!r) count++;
        }

        // Формуємо новий масив (копію без локальних максимумів)
        int[] result = new int[count];
        int idx = 0;
        for (int i = 0; i < n; i++) {
            if (!remove[i]) {
                result[idx++] = array[i];
            }
        }

        return result;
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        String line = scanner.nextLine().trim();
        scanner.close();

        // Прибираємо дужки та коми, щоб можна було вводити як [18, 1, ...] або просто числа
        line = line.replace("[", "").replace("]", "").replace(",", " ");
        String[] parts = line.trim().split("\\s+");

        int[] arr = new int[parts.length];
        for (int i = 0; i < parts.length; i++) {
            arr[i] = Integer.parseInt(parts[i]);
        }

        System.out.println(Arrays.toString(removeLocalMaxima(arr)));
    }
}