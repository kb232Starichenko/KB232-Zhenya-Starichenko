import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class Meet {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        System.out.print("Скільки людей? ");

        if (!scanner.hasNextInt()) {
            scanner.close();
            return;
        }

        int count = scanner.nextInt();
        scanner.nextLine(); // прибираємо перенос рядка після числа

        // Перевірка: якщо кількість <= 0 (від'ємна або 0)
        if (count <= 0) {
            System.out.println("Oh, it looks like there is no one here");
        } else {
            // Цикл по кількості незнайомців
            for (int i = 1; i <= count; i++) {
                System.out.print("Введіть ім'я " + i + ": ");
                if (!scanner.hasNextLine()) {
                    break;
                }
                String name = scanner.nextLine();
                System.out.println("Hello, " + name);
            }
        }

        scanner.close();
    }
}