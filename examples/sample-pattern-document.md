# Adapter Pattern

## Overview

The Adapter pattern (also known as Wrapper) is a structural design pattern that allows objects with incompatible interfaces to collaborate. It acts as a bridge between two incompatible interfaces by wrapping an existing class with a new interface.

## History

The Adapter pattern was documented by the Gang of Four (Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides) in their seminal 1994 book "Design Patterns: Elements of Reusable Object-Oriented Software". The pattern has been widely used in software engineering ever since.

## Problem It Solves

Sometimes you need to use an existing class, but its interface doesn't match the one you need. The Adapter pattern solves this by creating a middle-layer class that translates the interface of one class into an interface expected by the clients.

## When to Use

- You want to use an existing class, but its interface doesn't match the one you need
- You want to create a reusable class that cooperates with unrelated or unforeseen classes
- You need to use several existing subclasses, but it's impractical to adapt their interface by subclassing every one
- You're working with legacy code that you cannot modify directly

## Related Patterns

- **Bridge**: Similar structure but different intent. Bridge separates abstraction from implementation, while Adapter makes existing interfaces work together
- **Decorator**: Enhances an object without changing its interface, while Adapter changes the interface
- **Proxy**: Provides the same interface, while Adapter provides a different interface
- **Facade**: Provides a simplified interface to a complex subsystem

## Advantages

- **Single Responsibility Principle**: You can separate the interface or data conversion code from the primary business logic
- **Open/Closed Principle**: You can introduce new types of adapters without breaking existing client code
- **Flexibility**: Allows you to work with incompatible interfaces
- **Reusability**: Enables reuse of existing functionality with different interfaces

## Disadvantages

- **Complexity**: Increases overall code complexity by introducing additional classes
- **Performance**: May introduce a slight performance overhead due to the extra layer of indirection
- **Over-engineering**: Can be overkill for simple interface mismatches

## Implementation Details

The Adapter pattern can be implemented in two ways:

### Class Adapter (using inheritance)

Uses multiple inheritance to adapt one interface to another. The adapter inherits from both the target interface and the adaptee.

### Object Adapter (using composition)

Uses composition to wrap the adaptee. The adapter holds an instance of the adaptee and delegates calls to it. This is more flexible and commonly used.

Key components:

1. **Target**: The interface that the client expects
2. **Adaptee**: The existing interface that needs adapting
3. **Adapter**: Converts the Adaptee interface to the Target interface
4. **Client**: Works with objects through the Target interface

## Code Examples

### Java Implementation

```java
// Target interface
interface MediaPlayer {
    void play(String audioType, String fileName);
}

// Adaptee class
class AdvancedMediaPlayer {
    public void playVlc(String fileName) {
        System.out.println("Playing vlc file: " + fileName);
    }
    
    public void playMp4(String fileName) {
        System.out.println("Playing mp4 file: " + fileName);
    }
}

// Adapter class
class MediaAdapter implements MediaPlayer {
    private AdvancedMediaPlayer advancedPlayer;
    
    public MediaAdapter(String audioType) {
        if (audioType.equalsIgnoreCase("vlc")) {
            advancedPlayer = new AdvancedMediaPlayer();
        } else if (audioType.equalsIgnoreCase("mp4")) {
            advancedPlayer = new AdvancedMediaPlayer();
        }
    }
    
    @Override
    public void play(String audioType, String fileName) {
        if (audioType.equalsIgnoreCase("vlc")) {
            advancedPlayer.playVlc(fileName);
        } else if (audioType.equalsIgnoreCase("mp4")) {
            advancedPlayer.playMp4(fileName);
        }
    }
}

// Client code
class AudioPlayer implements MediaPlayer {
    private MediaAdapter mediaAdapter;
    
    @Override
    public void play(String audioType, String fileName) {
        if (audioType.equalsIgnoreCase("mp3")) {
            System.out.println("Playing mp3 file: " + fileName);
        } else if (audioType.equalsIgnoreCase("vlc") || 
                   audioType.equalsIgnoreCase("mp4")) {
            mediaAdapter = new MediaAdapter(audioType);
            mediaAdapter.play(audioType, fileName);
        } else {
            System.out.println("Invalid media type: " + audioType);
        }
    }
}

// Usage
public class AdapterPatternDemo {
    public static void main(String[] args) {
        AudioPlayer audioPlayer = new AudioPlayer();
        
        audioPlayer.play("mp3", "song.mp3");
        audioPlayer.play("mp4", "video.mp4");
        audioPlayer.play("vlc", "movie.vlc");
    }
}
```

### Python Implementation

```python
from abc import ABC, abstractmethod

# Target interface
class MediaPlayer(ABC):
    @abstractmethod
    def play(self, audio_type: str, file_name: str):
        pass

# Adaptee class
class AdvancedMediaPlayer:
    def play_vlc(self, file_name: str):
        print(f"Playing vlc file: {file_name}")
    
    def play_mp4(self, file_name: str):
        print(f"Playing mp4 file: {file_name}")

# Adapter class
class MediaAdapter(MediaPlayer):
    def __init__(self, audio_type: str):
        self.advanced_player = AdvancedMediaPlayer()
        self.audio_type = audio_type
    
    def play(self, audio_type: str, file_name: str):
        if audio_type.lower() == "vlc":
            self.advanced_player.play_vlc(file_name)
        elif audio_type.lower() == "mp4":
            self.advanced_player.play_mp4(file_name)

# Client code
class AudioPlayer(MediaPlayer):
    def play(self, audio_type: str, file_name: str):
        if audio_type.lower() == "mp3":
            print(f"Playing mp3 file: {file_name}")
        elif audio_type.lower() in ["vlc", "mp4"]:
            adapter = MediaAdapter(audio_type)
            adapter.play(audio_type, file_name)
        else:
            print(f"Invalid media type: {audio_type}")

# Usage
if __name__ == "__main__":
    player = AudioPlayer()
    
    player.play("mp3", "song.mp3")
    player.play("mp4", "video.mp4")
    player.play("vlc", "movie.vlc")
```

## Real-World Examples

- **Java I/O Streams**: `InputStreamReader` adapts an `InputStream` to a `Reader`
- **Collections Framework**: `Arrays.asList()` adapts an array to a List interface
- **Legacy System Integration**: Adapting old APIs to work with modern frameworks
- **Third-party Libraries**: Wrapping external libraries to match your application's interface

## Conclusion

The Adapter pattern is a powerful tool for making incompatible interfaces work together. It promotes code reusability and flexibility while maintaining clean separation of concerns. However, it should be used judiciously to avoid unnecessary complexity in simple scenarios.
