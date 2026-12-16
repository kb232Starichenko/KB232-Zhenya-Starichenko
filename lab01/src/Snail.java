import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class Snail {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        // Зчитуємо три цілі числа: a (підйом вдень), b (сповзання вночі), h (висота дерева)
        int a = scanner.nextInt();
        int b = scanner.nextInt();
        int h = scanner.nextInt();
        scanner.close();

        // Якщо за вдень равлик піднімається не більше, ніж сповзає за ніч,
        // і при цьому висота дерева більша за денний підйом — вершини не досягти
        if (a <= b) {
            if (h <= a) {
                System.out.println(1);
            } else {
                System.out.println("Impossible");
            }
        } else {
            // Кількість днів: за останній день равлик не сповзає
            int days = 1 + (h - a) / (a - b);
            if ((h - a) % (a - b) != 0) {
                days++;
            }
            System.out.println(days);
        }
    }
}
