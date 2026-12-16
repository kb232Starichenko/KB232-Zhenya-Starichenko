import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class ElectronicClock {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8);

        int seconds = scanner.nextInt();
        scanner.close();

        int hours = (seconds / 3600) % 24;
        int minutes = (seconds % 3600) / 60;
        int secs = seconds % 60;

        System.out.printf("%d:%02d:%02d%n", hours, minutes, secs);
    }
}