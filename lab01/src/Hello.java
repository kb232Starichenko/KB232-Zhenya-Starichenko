import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class Hello {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        if (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            System.out.println("Hello, " + line);
        }

        scanner.close();
    }
}