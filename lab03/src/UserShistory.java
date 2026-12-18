public class UserStory extends Ticket {
    private final UserStory[] dependencies;

    public UserStory(int id, String name, int estimate) {
        this(id, name, estimate, new UserStory[0]);
    }

    public UserStory(int id, String name, int estimate, UserStory[] dependencies) {
        super(id, name, estimate);
        this.dependencies = dependencies == null ? new UserStory[0] : dependencies.clone();
    }

    public UserStory[] getDependencies() {
        return dependencies.clone();
    }

    @Override
    public void complete() {
        for (UserStory dep : dependencies) {
            if (dep != null && !dep.isCompleted()) {
                return; // не можна завершити, якщо залежність ще не завершена
            }
        }
        super.complete();
    }

    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        sb.append("[UserStory ").append(getId()).append("] ").append(getName());
        if (dependencies.length > 0) {
            sb.append(" (dependencies: ");
            for (int i = 0; i < dependencies.length; i++) {
                if (i > 0) sb.append(", ");
                sb.append(dependencies[i] != null ? dependencies[i].getName() : "null");
            }
            sb.append(")");
        }
        return sb.toString();
    }
}