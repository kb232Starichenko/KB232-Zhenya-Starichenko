import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Scanner;

public class CycleSwap {
    // Зсув вправо на 1 позицію
    public static void cycleSwap(int[] array) {
        cycleSwap(array, 1);
    }

    // Зсув вправо на shift позицій
    public static void cycleSwap(int[] array, int shift) {
        if (array == null || array.length <= 1 || shift == 0) {
            return;
        }

        shift = shift % array.length;
        int[] temp = new int[array.length];

        for (int i = 0; i < array.length; i++) {
            temp[(i + shift) % array.length] = array[i];
        }

        System.arraycopy(temp, 0, array, 0, array.length);
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        String line = scanner.nextLine().trim();
        line = line.replace("[", "").replace("]", "").replace(",", " ");
        String[] parts = line.trim().split("\\s+");

        int[] arr = new int[parts.length];
        for (int i = 0; i < parts.length; i++) {
            arr[i] = Integer.parseInt(parts[i]);
        }

        // Приклад 1: зсув на 1
        int[] copy1 = Arrays.copyOf(arr, arr.length);
        cycleSwap(copy1);
        System.out.println("Зсув на 1: " + Arrays.toString(copy1));

        // Приклад 2: зсув на 3
        int[] copy2 = Arrays.copyOf(arr, arr.length);
        cycleSwap(copy2, 3);
        System.out.println("Зсув на 3: " + Arrays.toString(copy2));

        scanner.close();
    }
}