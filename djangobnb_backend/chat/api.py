from django.http import JsonResponse

from rest_framework.decorators import api_view

from .models import Conversation, ConversationMessage
from .serializers import ConversationListSerializer, ConversationDetailSerializer, ConversationMessageSerializer

from useraccount.models import User


@api_view(['GET'])
def conversations_list(request):
    serializer = ConversationListSerializer(request.user.conversations.all(), many=True)

    return JsonResponse(serializer.data, safe=False)


@api_view(['GET'])
def conversations_detail(request, pk):
    conversation = request.user.conversations.get(pk=pk)

    conversation_serializer = ConversationDetailSerializer(conversation, many=False)
    messages_serializer = ConversationMessageSerializer(conversation.messages.all(), many=True)

    return JsonResponse({
        'conversation': conversation_serializer.data,
        'messages': messages_serializer.data
    }, safe=False)

@api_view(['GET'])
def conversations_start(request, user_id):
    conversations = Conversation.objects.filter(users__in=[user_id]).filter(users__in=[request.user.id])
    #Conversation.objects.filter(users=request.user).filter(users=user_id) # cleaner
    #Conversation.objects.filter(users=request.user).filter(users=user_id).distinct() #more precise

    if conversations.count() > 0:
        conversation = conversations.first()
        
        return JsonResponse({'success': True, 'conversation_id': conversation.id})
    else:
        user = User.objects.get(pk=user_id)
        conversation = Conversation.objects.create()
        conversation.users.add(request.user)
        conversation.users.add(user)

        return JsonResponse({'success': True, 'conversation_id': conversation.id})
    
#A BETTER REWRITE OF THE ABOVE FUNCTION
# @api_view(['POST'])
# def conversation_create_or_get(request):
    user_id = request.data.get('user_id')
    other_user = User.objects.get(pk=user_id)

    conversation = Conversation.objects.filter(
        users=request.user
    ).filter(
        users=other_user
    ).first()

    if not conversation:
        conversation = Conversation.objects.create()
        conversation.users.add(request.user, other_user)

    return JsonResponse({
        "conversation_id": conversation.id
    })