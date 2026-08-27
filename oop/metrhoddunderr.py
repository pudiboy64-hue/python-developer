# # class employee:
    
# #     def __init__(self,name):
# #         self.name = name
# #     def __len__(self):
# #         i=0
# #         for c in self.name:
# #          i = i + 1
# #         return i        
# #     def __str__(self):
# #        return f"the employee name is {self.name}str"
# #     def __repr__(self):
# #        return f"the employee name is {self.name} repr"
# #     def __call__(self, *args, **kwds):
# #        print("the function callling function")
# # CLASS Item:
# #     CONSTRUCTOR(name, price):
# #         SET self.name = name
# #         SET self.price = price

# # CLASS ShoppingCart:
# #     CONSTRUCTOR():
# #         SET self.items = EMPTY DICTIONARY // Stores {Item_Name: Quantity}
# #         SET self.prices = EMPTY DICTIONARY // Stores {Item_Name: Price}

# #     METHOD REPRESENTATION_STRING():
# #         RETURN a summary string showing all items and quantities

# #     METHOD LENGTH():
# #         RETURN the sum of all item quantities in the cart

# #     METHOD GET_ITEM(item_name):
# # #         IF item_name exists in self.items:
# # #             RETURN self.items[item_name]
# # #         ELSE:
# # #             RETURN 0

# # #     METHOD SET_ITEM(item_name, quantity):
# # #         IF quantity <= 0:
# # #             REMOVE item_name from self.items and self.prices
# # #         ELSE:
# # #             SET self.items[item_name] = quantity

# # #     METHOD CONTAINS(item_name):
# # #         RETURN TRUE if item_name exists in self.items, ELSE FALSE
# # class Items:
# #     def __init__(self,name,price):
# #         self.name=name
# #         self.price=price
# # class ShoppingCart:
# #     def __init__(self):
# #         self.items= {}
# #         self.prices={}
# #     def add_product(self,items,quantity=1):
# #         if items.name  not in self.items:
# #             self.items[items.name]=0
# #             self.prices[items.name]=items.price
# #         self.items[items.name]+=quantity
# #     def __str__(self):
# #         if not  self.items:     
# #             return "your shop is empty"
# #         lines=[f"{name} x{qty} (${self.prices[name]*qty})" for name,qty in self.items.items()]
# #         return "shopping cart:\n"+"\n".join(lines)  
# #     def __len__(self):
# #         return sum(self.items.values()) 
# #     def __getitem__(self, item_name):
# #         return self.items.get(item_name, 0)
# #     def __setitem__(self, item_name, quantity):
# #         if quantity <= 0:
# #             self.items.pop(item_name, None)
# #             self.prices.pop(item_name, None)
# #         else:
# #             self.items[item_name] = quantity
# #     def __contains__(self, item_name):
# #         return item_name in self.items
# # laptop = Items("Laptop", 1200)
# # mouse = Items("Wireless Mouse", 25)

# # # Initialize cart
# # cart = ShoppingCart()

# # # Add items
# # cart.add_product(laptop, 1)pass
# # cart.add_product(mouse, 2)

# # # Test __str__
# # print(cart)
# # # Output:
# # # Shopping Cart:
# # # Laptop x1 ($1200)
# # # Wireless Mouse x2 ($50)

# # # Test __len__ (total items, not distinct product types)
# # print(f"Total items in cart: {len(cart)}") 
# # # Output: Total items in cart: 3

# # # Test __contains__
# # print("Laptop" in cart)  # Output: True
# # print("Keyboard" in cart)  # Output: False

# # # Test __getitem__ (bracket lookup)
# # print(f"Quantity of Mice: {cart['Wireless Mouse']}")  
# # # Output: Quantity of Mice: 2

# # # Test __setitem__ (bracket assignment to change or remove items)
# # cart["Wireless Mouse"] = 5  # Changes quantity to 5
# # cart["Laptop"] = 0          # Removes Laptop entirely because quantity is 0

# # print("\n--- Updated Cart ---")
# # print(cart)    

# CLASS Song:
#     CONSTRUCTOR(title, artist, duration_in_minutes):
#         SET self.title = title
#         SET self.artist = artist
#         SET self.duration = duration_in_minutes

# CLASS Playlist:
#     CONSTRUCTOR(playlist_name):
#         SET self.name = playlist_name
#         SET self.songs_list = EMPTY LIST // Holds Song objects

#     METHOD ADD_SONG(song_object):
#         APPEND song_object TO self.songs_list

#     // --- REPRESENTS: len(playlist) ---
#     METHOD LENGTH():
#         SET total_duration = 0
#         FOR EACH song IN self.songs_list:
#             ADD song.duration TO total_duration
#         RETURN total_duration

#     // --- REPRESENTS: playlist[index_or_title] ---
#     METHOD GET_ITEM(key):
#         IF key IS A NUMBER:
#             RETURN self.songs_list[key] // Fetch by track position
            
#         IF key IS A TEXT STRING:
#             FOR EACH song IN self.songs_list:
#                 IF song.title EQUALS key:
#                     RETURN song // Fetch by track name
                    
#         RETURN ERROR "Song or index not found"

#     // --- REPRESENTS: playlist1 + playlist2 ---
#     METHOD ADD_OPERATOR(other_playlist):
#         CREATE new_playlist WITH NAME (self.name + " & " + other_playlist.name)
        
#         FOR EACH song IN self.songs_list:
#             new_playlist.ADD_SONG(song)
            
#         FOR EACH song IN other_playlist.songs_list:
#             new_playlist.ADD_SONG(song)
            
#         RETURN new_playlist
class Song:
    def __init__(self, title, artist, during_in_min):
        self.title = title
        self.artist = artist
        self.duration = during_in_min

class Playlists:
    def __init__(self, playlist_name):
        self.name = playlist_name
        self.song_name = []  # This list holds the Song objects

    def add(self, song_object):
        # FIX: Remove the 'None' check so songs can actually be added
        self.song_name.append(song_object)

    def __len__(self):
        total_duration = 0
        for song in self.song_name:
            # FIX: Use += to add up all durations, not overwrite them
            total_duration += song.duration
        return total_duration                

    def __getitem__(self, key):
        # FIX: Use isinstance() for proper type checking
        if isinstance(key, int):
            return self.song_name[key]
        
        if isinstance(key, str):
            for song in self.song_name:
                if song.title == key:
                    return song
            # If the loop finishes and no song matches the string title
            raise KeyError(f"Song titled '{key}' not found")
        
        # If the key is neither an int nor a str
        raise TypeError("Index must be an integer or a string title")

    # ✨ YOUR NEW ADD METHOD IMPLEMENTATION
    def __add__(self, other):
        # Check if we are actually adding two Playlist objects together
        if isinstance(other, Playlists):
            # 1. Create a brand new mega-playlist object
            combined_name = f"{self.name} & {other.name}"
            new_playlist = Playlists(combined_name)
            
            # 2. Add songs from the first playlist (self)
            for song in self.song_name:
                new_playlist.add(song)
                
            # 3. Add songs from the second playlist (other)
            for song in other.song_name:
                new_playlist.add(song)
                
            # 4. Return the brand new combined playlist
            return new_playlist
            
        # Return NotImplemented if trying to add a playlist to a non-playlist object
        return NotImplemented
# Create some songs
song1 = Song("Bohemian Rhapsody", "Queen", 6)
song2 = Song("Stairway to Heaven", "Led Zeppelin", 8)
song3 = Song("Thriller", "Michael Jackson", 5)

# Build Playlist 1
rock_list = Playlists("Classic Rock")
rock_list.add(song1)
rock_list.add(song2)

# Build Playlist 2
pop_list = Playlists("80s Pop")
pop_list.add(song3)

# 1. Test __len__ (calculates total running time)
print(f"Rock playlist duration: {len(rock_list)} mins")  
# Output: Rock playlist duration: 14 mins

# 2. Test __getitem__ (by numerical index)
first_song = rock_list[0]
print(f"First track: {first_song.title}")  
# Output: First track: Bohemian Rhapsody

# 3. Test __getitem__ (by string title search)
found_song = rock_list["Stairway to Heaven"]
print(f"Found track artist: {found_song.artist}")  
# Output: Found track artist: Led Zeppelin

# 4. Test __add__ (combining playlists with '+')
mega_list = rock_list + pop_list
print(f"New Playlist Name: {mega_list.name}")  
# Output: New Playlist Name: Classic Rock & 80s Pop
print(f"Total Combined Duration: {len(mega_list)} mins")  
# Output: Total Combined Duration: 19 mins
