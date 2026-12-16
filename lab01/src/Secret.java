import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class Secret {
    final static int password = 1234;

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);
        int input = scanner.nextInt();
        scanner.close();

        if (input == password) {
            System.out.println("Hello, Agent");
        } else {
            System.out.println("Access denied");
        }
    }
} 