import java.util.Scanner;

public class MeetStrangers {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Скільки людей? ");
        if (!scanner.hasNextInt()) {
            scanner.close();
            return;
        }

        int count = scanner.nextInt();
        scanner.nextLine(); // прибираємо символ переносу рядка після числа

        if (count <= 0) {
            System.out.println("Oh, it looks like there is no one here");
        } else {
            for (int i = 1; i <= count; i++) {
                System.out.print("Введіть ім'я " + i + ": ");
                String name = scanner.nextLine();
                System.out.println("Hello, " + name);
            }
        }

        scanner.close();
    }
}