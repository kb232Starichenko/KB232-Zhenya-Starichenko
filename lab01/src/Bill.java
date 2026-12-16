import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class Bill {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        double bill = scanner.nextDouble(); // загальна сума рахунку
        int friends = scanner.nextInt();    // кількість друзів
        scanner.close();

        // Перевірки: від'ємний рахунок або нульова (чи від'ємна) кількість друзів
        if (bill < 0 || friends <= 0) {
            System.out.println("Некоректні дані");
        } else {
            // Додаємо 10% чайових і ділимо порівну
            double total = bill * 1.10;
            double part = total / friends;

            // Виводимо без зайвих нулів (якщо ціле — без .0)
            if (part == (long) part) {
                System.out.println((long) part);
            } else {
                System.out.println(part);
            }
        }
    }
}